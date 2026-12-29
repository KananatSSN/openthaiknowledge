"""Q12: a test cross giving 4:1:1:4 has too few new pairings for free assortment: the genes are linked (ง)."""

PICTURE = {
    'linked': 'near',
    'apart': 'free',
    'whole': 'locked',
    'other': 'swapped',
}
# cross: offspring (AB, Ab, aB, ab) in tens
FACTS = {
    'free': (5, 5, 5, 5),
    'near': (8, 2, 2, 8),
    'locked': (10, 0, 0, 10),
    'swapped': (2, 8, 8, 2),
}
WANTED = {
    'linked': lambda f: f[0] == 4 * f[1] and f[3] == 4 * f[2],
    'apart': lambda f: len(set(f)) == 1,
    'whole': lambda f: f[1] == f[2] == 0,
    'other': lambda f: f[1] == 4 * f[0] and f[2] == 4 * f[3],
}


def solve(case='linked', parts=('free', 'near', 'locked', 'swapped')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='linked', parts=('free', 'near', 'locked', 'swapped')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose test cross departs from 1:1:1:1; selfing ratios 9:3:3:1 and testcross 1:1:1:1 are free."""
    options = {"ก": ("self", (9, 3, 3, 1)), "ข": ("self", (1, 1, 1, 1)), "ค": ("test", (1, 1, 1, 1)), "ง": ("test", (4, 1, 1, 4))}
    return [mark for mark, (kind, ratio) in options.items() if kind == "test" and ratio[1] + ratio[2] < ratio[0] + ratio[3]]


PARAMS = {"case": 'linked', "parts": ('free', 'near', 'locked', 'swapped')}
VARIANTS = [{"case": c, "parts": ('locked', 'free', 'swapped', 'near')} for c in PICTURE if c != 'linked']
ANSWER = solve(**PARAMS)
