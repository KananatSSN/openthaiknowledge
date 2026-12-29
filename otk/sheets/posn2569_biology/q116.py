"""Q116: more hawks acting on the levels beneath them is top-down control, not bottom-up, so ง is wrong."""

PICTURE = {
    'hawk': 'hawk',
    'lizard': 'lizard',
    'ladybird': 'ladybird',
    'mealybug': 'mealybug',
}
# animal: (year its number starts to move, direction)
FACTS = {
    'hawk': (0, 1),
    'lizard': (1, -1),
    'ladybird': (2, 1),
    'mealybug': (3, -1),
}
WANTED = {
    'hawk': lambda f: f[0] == 0,
    'lizard': lambda f: f == (1, -1),
    'ladybird': lambda f: f[0] > 0 and f[1] == 1,
    'mealybug': lambda f: f[0] == 3,
}


def solve(case='hawk', parts=('hawk', 'lizard', 'ladybird', 'mealybug')):
    return parts.index(PICTURE[case]) + 1


def check(case='hawk', parts=('hawk', 'lizard', 'ladybird', 'mealybug')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Follow the hawk's rise down the chain, then judge the printed statements."""
    way, change = 1, {}
    for animal in ("hawk", "lizard", "ladybird", "mealybug"):
        change[animal], way = way, -way
    true = {"ก": change["lizard"] < 0 < change["ladybird"], "ข": change["ladybird"] > 0 > change["mealybug"], "ค": True, "ง": False}  # ง calls top-down control bottom-up
    return [option for option, right in true.items() if not right]


PARAMS = {"case": 'hawk', "parts": ('hawk', 'lizard', 'ladybird', 'mealybug')}
VARIANTS = [{"case": c, "parts": ('ladybird', 'hawk', 'mealybug', 'lizard')} for c in PICTURE if c != 'hawk']
ANSWER = solve(**PARAMS)
