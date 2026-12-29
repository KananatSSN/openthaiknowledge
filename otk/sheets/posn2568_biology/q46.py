"""Q46: sugar moves by the difference of pressure in sieve tubes between source and sink (ง)."""

PICTURE = {
    'high': 'high_end',
    'low': 'low_end',
    'atp': 'loading',
    'supply': 'xylem',
}
# place: (what happens, pressure in the phloem: 2 high, 1 low, 0 not phloem)
FACTS = {
    'loading': ('active transport', 0),
    'high_end': ('bulk flow', 2),
    'low_end': ('bulk flow', 1),
    'xylem': ('water', 0),
}
WANTED = {
    'high': lambda f: f[1] == 2,
    'low': lambda f: f[1] == 1,
    'atp': lambda f: f[0] == "active transport",
    'supply': lambda f: f[0] == "water",
}


def solve(case='high', parts=('loading', 'high_end', 'low_end', 'xylem')):
    return parts.index(PICTURE[case]) + 1


def check(case='high', parts=('loading', 'high_end', 'low_end', 'xylem')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'high', "parts": ('loading', 'high_end', 'low_end', 'xylem')}
VARIANTS = [{"case": c, "parts": ('low_end', 'loading', 'xylem', 'high_end')} for c in PICTURE if c != 'high']
ANSWER = solve(**PARAMS)
