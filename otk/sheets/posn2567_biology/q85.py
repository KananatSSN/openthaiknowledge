"""Q85: when each parent carries one strong trait, 6 of 16 of the F2 look like a parent (ง)."""

PICTURE = {
    'six': 'crossed',
    'ten': 'coupled',
    'bodies': 'body_only',
    'eyes': 'eyes_only',
}
# parents: body G grey or g ebony, eyes R red or r purple, both homozygous
FACTS = {
    'coupled': ('GR', 'gr'),
    'crossed': ('Gr', 'gR'),
    'body_only': ('GR', 'gR'),
    'eyes_only': ('GR', 'Gr'),
}
WANTED = {
    'six': lambda f: like_parent(f) == 6,
    'ten': lambda f: like_parent(f) == 10,
    'bodies': lambda f: f[0][0] != f[1][0] and f[0][1] == f[1][1],
    'eyes': lambda f: f[0][0] == f[1][0] and f[0][1] != f[1][1],
}


def solve(case='six', parts=('coupled', 'crossed', 'body_only', 'eyes_only')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='six', parts=('coupled', 'crossed', 'body_only', 'eyes_only')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def like_parent(parents):
    """Sixteenths of the F2 that look like one of the parents, from the whole square."""
    from itertools import product
    first, second = parents
    gametes = [a + b for a, b in product(first[0] + second[0], first[1] + second[1])]
    looks = [("G" if "G" in one[0] + two[0] else "g") + ("R" if "R" in one[1] + two[1] else "r") for one in gametes for two in gametes]
    return sum(look in parents for look in looks)


def paper():
    """The option with two unlinked autosomal genes whose square gives 6 of 16."""
    chromosome = {"vg": 2, "pr": 2, "y": 1, "w": 1, "v": 1, "e": 3}
    options = {"ก": (("vg", "pr"), ("GR", "gr")), "ข": (("y", "w"), ("gr", "GR")),
               "ค": (("v", "vg"), ("gR", "Gr")), "ง": (("pr", "e"), ("Gr", "gR"))}
    return [mark for mark, ((one, other), parents) in options.items()
            if 1 not in (chromosome[one], chromosome[other]) and chromosome[one] != chromosome[other] and like_parent(parents) == 6]


PARAMS = {"case": 'six', "parts": ('coupled', 'crossed', 'body_only', 'eyes_only')}
VARIANTS = [{"case": c, "parts": ('body_only', 'coupled', 'eyes_only', 'crossed')} for c in PICTURE if c != 'six']
ANSWER = solve(**PARAMS)
