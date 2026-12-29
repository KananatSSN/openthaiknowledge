"""Q72: in exponential growth the rate per head is the same at A, B and C (ง)."""

PICTURE = {
    'steep': 'late',
    'same': 'early',
    'half': 'middle',
    'limit': 'full',
}
# point: (curve, time)
FACTS = {
    'early': ('free', 2.0),
    'late': ('free', 6.4),
    'middle': ('limited', 7.08),
    'full': ('limited', 14.0),
}
WANTED = {
    'steep': lambda f: f == ("free", 6.4),
    'same': lambda f: f == ("free", 2.0),
    'half': lambda f: f[1] == 7.08,
    'limit': lambda f: f[1] == 14.0,
}


def solve(case='steep', parts=('early', 'late', 'middle', 'full')):
    return parts.index(PICTURE[case]) + 1


def check(case='steep', parts=('early', 'late', 'middle', 'full')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'steep', "parts": ('early', 'late', 'middle', 'full')}
VARIANTS = [{"case": c, "parts": ('middle', 'early', 'full', 'late')} for c in PICTURE if c != 'steep']
ANSWER = solve(**PARAMS)
