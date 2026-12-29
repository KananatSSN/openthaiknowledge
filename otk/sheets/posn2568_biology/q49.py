"""Q49: chrysanthemum needs a long unbroken night, so lamps from 17:00 to 20:00 keep it growing leaves (ข)."""

PICTURE = {
    'flower': 'short',
    'break': 'flash',
    'farmer': 'evening_lamp',
    'summer': 'long',
}
# day: (longest unbroken night in hours, lamp used)
FACTS = {
    'short': (13, False),
    'long': (8, False),
    'flash': (6.4, True),
    'evening_lamp': (10, True),
}
WANTED = {
    'flower': lambda f: f[0] > 10.5,
    'break': lambda f: f[1] and f[0] < 7,
    'farmer': lambda f: f[1] and f[0] > 7,
    'summer': lambda f: not f[1] and f[0] < 10.5,
}


def solve(case='flower', parts=('short', 'long', 'flash', 'evening_lamp')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='flower', parts=('short', 'long', 'flash', 'evening_lamp')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'flower', "parts": ('short', 'long', 'flash', 'evening_lamp')}
VARIANTS = [{"case": c, "parts": ('flash', 'short', 'evening_lamp', 'long')} for c in PICTURE if c != 'flower']
ANSWER = solve(**PARAMS)
