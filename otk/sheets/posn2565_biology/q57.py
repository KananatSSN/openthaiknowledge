"""Q57: sugar made equals sugar burnt, so nothing is left for growth (ก)."""

PICTURE = {
    'same': 'even',
    'more': 'gain',
    'less': 'loss',
    'none': 'dark',
}
# week: (sugar made, sugar burnt)
FACTS = {
    'even': (4, 4),
    'gain': (8, 4),
    'loss': (2, 4),
    'dark': (0, 4),
}
WANTED = {
    'same': lambda f: f[0] == f[1],
    'more': lambda f: f[0] > f[1],
    'less': lambda f: 0 < f[0] < f[1],
    'none': lambda f: f[0] == 0,
}


def solve(case='same', parts=('even', 'gain', 'loss', 'dark')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='same', parts=('even', 'gain', 'loss', 'dark')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'same', "parts": ('even', 'gain', 'loss', 'dark')}
VARIANTS = [{"case": c, "parts": ('loss', 'even', 'dark', 'gain')} for c in PICTURE if c != 'same']
ANSWER = solve(**PARAMS)
