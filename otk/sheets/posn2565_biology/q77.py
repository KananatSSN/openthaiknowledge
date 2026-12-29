"""Q77: the copy is safest when the bad-tasting butterfly is the commoner one (ข)."""

PICTURE = {
    'best': 'many_bad',
    'none': 'none_bad',
    'half': 'even',
    'weak': 'few_bad',
}
# place: butterflies of the same look (bad tasting, tasty)
FACTS = {
    'many_bad': (9, 3),
    'even': (6, 6),
    'few_bad': (3, 9),
    'none_bad': (0, 12),
}
WANTED = {
    'best': lambda f: f[0] > f[1],
    'none': lambda f: f[0] == 0,
    'half': lambda f: f[0] == f[1],
    'weak': lambda f: 0 < f[0] < f[1],
}


def solve(case='best', parts=('many_bad', 'even', 'few_bad', 'none_bad')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='best', parts=('many_bad', 'even', 'few_bad', 'none_bad')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'best', "parts": ('many_bad', 'even', 'few_bad', 'none_bad')}
VARIANTS = [{"case": c, "parts": ('few_bad', 'many_bad', 'none_bad', 'even')} for c in PICTURE if c != 'best']
ANSWER = solve(**PARAMS)
