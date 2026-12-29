"""Q64: in an allergy mast cells release histamine, which causes sneezing and a runny nose (ค)."""

PICTURE = {
    'last': 'release',
    'first': 'make_ige',
    'arm': 'arm_mast',
    'again': 'bridge',
}
# step: (order, cell)
FACTS = {
    'make_ige': (1, 'plasma cell'),
    'arm_mast': (2, 'mast cell'),
    'bridge': (3, 'mast cell'),
    'release': (4, 'mast cell'),
}
WANTED = {
    'last': lambda f: f[0] == 4,
    'first': lambda f: f[1] == "plasma cell",
    'arm': lambda f: f[0] == 2,
    'again': lambda f: f[0] == 3,
}


def solve(case='last', parts=('make_ige', 'arm_mast', 'bridge', 'release')):
    return parts.index(PICTURE[case]) + 1


def check(case='last', parts=('make_ige', 'arm_mast', 'bridge', 'release')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'last', "parts": ('make_ige', 'arm_mast', 'bridge', 'release')}
VARIANTS = [{"case": c, "parts": ('bridge', 'make_ige', 'release', 'arm_mast')} for c in PICTURE if c != 'last']
ANSWER = solve(**PARAMS)
