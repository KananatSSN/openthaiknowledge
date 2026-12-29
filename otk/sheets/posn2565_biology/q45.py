"""Q45: a rising body temperature widens skin vessels and sets off sweating (ข)."""

PICTURE = {
    'hot': 'hot',
    'cold': 'cold',
    'blocked': 'no_sweat',
    'fright': 'cold_sweat',
}
# skin: (vessels wide, sweat out)
FACTS = {
    'hot': (True, True),
    'cold': (False, False),
    'no_sweat': (True, False),
    'cold_sweat': (False, True),
}
WANTED = {
    'hot': lambda f: f[0] and f[1],
    'cold': lambda f: not f[0] and not f[1],
    'blocked': lambda f: f[0] and not f[1],
    'fright': lambda f: f[1] and not f[0],
}


def solve(case='hot', parts=('hot', 'cold', 'no_sweat', 'cold_sweat')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hot', parts=('hot', 'cold', 'no_sweat', 'cold_sweat')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'hot', "parts": ('hot', 'cold', 'no_sweat', 'cold_sweat')}
VARIANTS = [{"case": c, "parts": ('no_sweat', 'hot', 'cold_sweat', 'cold')} for c in PICTURE if c != 'hot']
ANSWER = solve(**PARAMS)
