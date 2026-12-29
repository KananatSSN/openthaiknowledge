"""Q63: without the cells that make gastrin, less acid and pepsinogen are secreted, so there is less pepsin (ค) and the
pH rises."""

PICTURE = {
    'cells lost': 'no_g_cells',
    'healthy': 'healthy',
    'tumour': 'tumour',
    'drug': 'acid_blocker',
}
# patient: (gastrin, acid, pepsin), healthy = 100
FACTS = {
    'healthy': (100, 100, 100),
    'no_g_cells': (0, 30, 35),
    'tumour': (240, 230, 220),
    'acid_blocker': (210, 25, 40),
}
WANTED = {
    'cells lost': lambda f: f[0] == 0,
    'healthy': lambda f: f == (100, 100, 100),
    'tumour': lambda f: min(f) > 100,
    'drug': lambda f: f[0] > 100 > f[1],
}


def solve(case='cells lost', parts=('healthy', 'no_g_cells', 'tumour', 'acid_blocker')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cells lost', parts=('healthy', 'no_g_cells', 'tumour', 'acid_blocker')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'cells lost', "parts": ('healthy', 'no_g_cells', 'tumour', 'acid_blocker')}
VARIANTS = [{"case": c, "parts": ('tumour', 'healthy', 'acid_blocker', 'no_g_cells')} for c in PICTURE if c != 'cells lost']
ANSWER = solve(**PARAMS)
