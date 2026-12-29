"""Q106: a young cycad embryo grows on the female gametophyte, wrapped in tissue of the parent sporophyte (ง). The liverwort's
sporophyte lives on its gametophyte, hornworts have no vessels, and a rice egg is in the ovule."""

PICTURE = {
    'embryo': 'embryo',
    'n': 'gametophyte',
    'coat': 'seed_coat',
    'scale': 'scale',
}
# part: (sets of chromosomes, whose generation)
FACTS = {
    'embryo': (2, 'new sporophyte'),
    'gametophyte': (1, 'female gametophyte'),
    'seed_coat': (2, 'parent, round the seed'),
    'scale': (2, 'parent, bears the seed'),
}
WANTED = {
    'embryo': lambda f: "new" in f[1],
    'n': lambda f: f[0] == 1,
    'coat': lambda f: "round" in f[1],
    'scale': lambda f: "bears" in f[1],
}


def solve(case='embryo', parts=('embryo', 'gametophyte', 'seed_coat', 'scale')):
    return parts.index(PICTURE[case]) + 1


def check(case='embryo', parts=('embryo', 'gametophyte', 'seed_coat', 'scale')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'embryo', "parts": ('embryo', 'gametophyte', 'seed_coat', 'scale')}
VARIANTS = [{"case": c, "parts": ('seed_coat', 'embryo', 'scale', 'gametophyte')} for c in PICTURE if c != 'embryo']
ANSWER = solve(**PARAMS)
