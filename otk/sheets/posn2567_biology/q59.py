"""Q59: at 320 ppm both curves still climb, so carbon dioxide limits both (ค)."""

PICTURE = {
    'flat': 'c4_high',
    'lowest': 'c3_low',
    'gain': 'c3_high',
    'early': 'c4_low',
}
# point: (kind of plant, carbon dioxide in ppm)
FACTS = {
    'c4_low': ('C4', 320),
    'c3_low': ('C3', 320),
    'c4_high': ('C4', 700),
    'c3_high': ('C3', 700),
}
WANTED = {
    'flat': lambda f: f == ("C4", 700),
    'lowest': lambda f: f == ("C3", 320),
    'gain': lambda f: f == ("C3", 700),
    'early': lambda f: f == ("C4", 320),
}


def solve(case='flat', parts=('c4_low', 'c3_low', 'c4_high', 'c3_high')):
    return parts.index(PICTURE[case]) + 1


def check(case='flat', parts=('c4_low', 'c3_low', 'c4_high', 'c3_high')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'flat', "parts": ('c4_low', 'c3_low', 'c4_high', 'c3_high')}
VARIANTS = [{"case": c, "parts": ('c4_high', 'c4_low', 'c3_high', 'c3_low')} for c in PICTURE if c != 'flat']
ANSWER = solve(**PARAMS)
