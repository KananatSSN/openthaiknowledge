"""Q59: maize, a C4 plant, uses water better than soybean, a C3 plant (ค)."""

PICTURE = {
    'pair': 'maize',
    'single': 'rice',
    'night': 'pineapple',
    'loss': 'waste',
}
# leaf: (cells that share the work, gas taken in at night); 0 cells means carbon lost
FACTS = {
    'rice': (1, False),
    'maize': (2, False),
    'pineapple': (1, True),
    'waste': (0, False),
}
WANTED = {
    'pair': lambda f: f[0] == 2,
    'single': lambda f: f == (1, False),
    'night': lambda f: f[1],
    'loss': lambda f: f[0] == 0,
}


def solve(case='pair', parts=('rice', 'maize', 'pineapple', 'waste')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pair', parts=('rice', 'maize', 'pineapple', 'waste')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pair', "parts": ('rice', 'maize', 'pineapple', 'waste')}
VARIANTS = [{"case": c, "parts": ('pineapple', 'rice', 'waste', 'maize')} for c in PICTURE if c != 'pair']
ANSWER = solve(**PARAMS)
