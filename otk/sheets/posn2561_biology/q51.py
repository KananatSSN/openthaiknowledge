"""Q51: two sex cells joining into a zygote is fertilization (ง)."""

PICTURE = {
    'join': 'join',
    'halve': 'halve',
    'sprout': 'sprout',
    'make': 'make',
}
# arrow: (process, sets of chromosomes before, after)
FACTS = {
    'halve': ('meiosis', 2, 1),
    'sprout': ('mitosis builds the small plant', 1, 1),
    'make': ('mitosis makes sex cells', 1, 1),
    'join': ('fertilization', 1, 2),
}
WANTED = {
    'join': lambda f: f[1] < f[2],
    'halve': lambda f: f[1] > f[2],
    'sprout': lambda f: "small plant" in f[0],
    'make': lambda f: "sex cells" in f[0],
}


def solve(case='join', parts=('halve', 'sprout', 'make', 'join')):
    return parts.index(PICTURE[case]) + 1


def check(case='join', parts=('halve', 'sprout', 'make', 'join')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The process that turns two n cells into one 2n cell."""
    before, after = 1, 2
    options = {"ก": lambda b, a: a == b, "ข": lambda b, a: a < b, "ค": lambda b, a: a == b, "ง": lambda b, a: a == 2 * b}
    assert FACTS["join"][1:] == (before, after)
    return [mark for mark, fits in options.items() if fits(before, after)]


PARAMS = {"case": 'join', "parts": ('halve', 'sprout', 'make', 'join')}
VARIANTS = [{"case": c, "parts": ('make', 'halve', 'join', 'sprout')} for c in PICTURE if c != 'join']
ANSWER = solve(**PARAMS)
