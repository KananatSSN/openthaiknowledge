"""Q13: fermentation gets its ATP from glycolysis (ข); the later steps only remake NAD+."""

PICTURE = {
    'no_oxygen': 'glycolysis',
    'most': 'chain',
    'none': 'link',
    'matrix': 'krebs',
}
# stage: (ATP for one glucose, needs oxygen to go on, place)
FACTS = {
    'glycolysis': (2, False, 'cytosol'),
    'link': (0, True, 'matrix'),
    'krebs': (2, True, 'matrix'),
    'chain': (28, True, 'inner membrane'),
}
WANTED = {
    'no_oxygen': lambda f: not f[1],
    'most': lambda f: f[0] > 10,
    'none': lambda f: f[0] == 0,
    'matrix': lambda f: f[0] == 2 and f[2] == "matrix",
}


def solve(case='no_oxygen', parts=('glycolysis', 'link', 'krebs', 'chain')):
    return parts.index(PICTURE[case]) + 1


def check(case='no_oxygen', parts=('glycolysis', 'link', 'krebs', 'chain')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'no_oxygen', "parts": ('glycolysis', 'link', 'krebs', 'chain')}
VARIANTS = [{"case": c, "parts": ('krebs', 'glycolysis', 'chain', 'link')} for c in PICTURE if c != 'no_oxygen']
ANSWER = solve(**PARAMS)
