"""Q62: many-lobed nucleus with fine granules in pus is a neutrophil, which engulfs bacteria (ค)."""

PICTURE = {
    'pus': 'neutrophil',
    'histamine': 'basophil',
    'worm': 'eosinophil',
    'memory': 'lymphocyte',
}
# cell: (lobes of the nucleus, granules)
FACTS = {
    'neutrophil': (5, 'fine'),
    'basophil': (2, 'dark'),
    'eosinophil': (2, 'orange'),
    'lymphocyte': (1, 'none'),
}
WANTED = {
    'pus': lambda f: f[0] == 5,
    'histamine': lambda f: f[1] == "dark",
    'worm': lambda f: f[1] == "orange",
    'memory': lambda f: f[1] == "none",
}


def solve(case='pus', parts=('neutrophil', 'basophil', 'eosinophil', 'lymphocyte')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pus', parts=('neutrophil', 'basophil', 'eosinophil', 'lymphocyte')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pus', "parts": ('neutrophil', 'basophil', 'eosinophil', 'lymphocyte')}
VARIANTS = [{"case": c, "parts": ('eosinophil', 'neutrophil', 'lymphocyte', 'basophil')} for c in PICTURE if c != 'pus']
ANSWER = solve(**PARAMS)
