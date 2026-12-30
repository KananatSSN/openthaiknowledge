"""Q45: cone plants, monocots and eudicots (C, D, E) have seeds (ข)."""

PICTURE = {
    'moss': 'moss',
    'whisk': 'whisk',
    'pine': 'pine',
    'bloom': 'bloom',
}
# end of the key: (pipes?, pipes in root and leaf too?, seeds?, cones?)
FACTS = {
    'moss': (False, False, False, False),
    'whisk': (True, False, False, False),
    'pine': (True, True, True, True),
    'bloom': (True, True, True, False),
}
WANTED = {
    'moss': lambda f: not f[0],
    'whisk': lambda f: f[0] and not f[1],
    'pine': lambda f: f[3],
    'bloom': lambda f: f[2] and not f[3],
}


def solve(case='moss', parts=('moss', 'whisk', 'pine', 'bloom')):
    return parts.index(PICTURE[case]) + 1


def check(case='moss', parts=('moss', 'whisk', 'pine', 'bloom')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Groups of the key that have seeds."""
    group = {"A": "moss", "B": "whisk", "C": "pine", "D": "bloom", "E": "bloom"}  # D and E differ only in seed leaves
    seeded = {letter for letter, plant in group.items() if FACTS[plant][2]}
    options = {"ก": "ACD", "ข": "CDE", "ค": "ABC", "ง": "BDE"}
    return [mark for mark, letters in options.items() if set(letters) == seeded]


PARAMS = {"case": 'moss', "parts": ('moss', 'whisk', 'pine', 'bloom')}
VARIANTS = [{"case": c, "parts": ('pine', 'moss', 'bloom', 'whisk')} for c in PICTURE if c != 'moss']
ANSWER = solve(**PARAMS)
