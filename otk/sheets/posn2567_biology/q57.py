"""Q57: a bean photosynthesises by day and respires at every hour (ง)."""

PICTURE = {
    'dip': 'bean',
    'night': 'cactus',
    'only': 'root',
    'high': 'maize',
}
# curve: (taken in by day, taken in at night, highest rate)
FACTS = {
    'bean': (True, False, 13),
    'maize': (True, False, 27),
    'cactus': (False, True, 9),
    'root': (False, False, -3),
}
WANTED = {
    'dip': lambda f: f[0] and f[2] < 20,
    'night': lambda f: f[1],
    'only': lambda f: f[2] < 0,
    'high': lambda f: f[2] > 20,
}


def solve(case='dip', parts=('bean', 'maize', 'cactus', 'root')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='dip', parts=('bean', 'maize', 'cactus', 'root')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'dip', "parts": ('bean', 'maize', 'cactus', 'root')}
VARIANTS = [{"case": c, "parts": ('cactus', 'bean', 'root', 'maize')} for c in PICTURE if c != 'dip']
ANSWER = solve(**PARAMS)
