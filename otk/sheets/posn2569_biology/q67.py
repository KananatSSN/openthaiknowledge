"""Q67: fast, deep breathing drives off carbon dioxide, so the blood's pH rises (ค)."""

PICTURE = {
    'hyper': 'fast_deep',
    'recovers': 'fast_then_normal',
    'quiet': 'quiet',
    'retains': 'too_shallow',
}
# curve: (CO2 driven off faster than made?, breathing returns to normal?)
FACTS = {
    'fast_deep': (1, False),
    'fast_then_normal': (1, True),
    'quiet': (0, False),
    'too_shallow': (-1, False),
}
WANTED = {
    'hyper': lambda f: f == (1, False),
    'recovers': lambda f: f[1],
    'quiet': lambda f: f[0] == 0,
    'retains': lambda f: f[0] < 0,
}


def solve(case='hyper', parts=('fast_deep', 'fast_then_normal', 'quiet', 'too_shallow')):
    return parts.index(PICTURE[case]) + 1


def check(case='hyper', parts=('fast_deep', 'fast_then_normal', 'quiet', 'too_shallow')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'hyper', "parts": ('fast_deep', 'fast_then_normal', 'quiet', 'too_shallow')}
VARIANTS = [{"case": c, "parts": ('quiet', 'fast_deep', 'too_shallow', 'fast_then_normal')} for c in PICTURE if c != 'hyper']
ANSWER = solve(**PARAMS)
