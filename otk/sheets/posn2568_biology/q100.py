"""Q100: with no wolves the deer outgrow the plants and then starve (ง)."""

PICTURE = {
    'starve': 'crash',
    'most': 'peak',
    'wolves': 'before',
    'free': 'boom',
}
# time: (deer, food left), as shares of the most
FACTS = {
    'before': (0.32, 0.86),
    'boom': (0.7, 0.62),
    'peak': (1.0, 0.34),
    'crash': (0.4, 0.14),
}
WANTED = {
    'starve': lambda f: f[1] < 0.2,
    'most': lambda f: f[0] == 1.0,
    'wolves': lambda f: f[1] > 0.8,
    'free': lambda f: f[0] == 0.7,
}


def solve(case='starve', parts=('before', 'boom', 'peak', 'crash')):
    return parts.index(PICTURE[case]) + 1


def check(case='starve', parts=('before', 'boom', 'peak', 'crash')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'starve', "parts": ('before', 'boom', 'peak', 'crash')}
VARIANTS = [{"case": c, "parts": ('peak', 'before', 'crash', 'boom')} for c in PICTURE if c != 'starve']
ANSWER = solve(**PARAMS)
