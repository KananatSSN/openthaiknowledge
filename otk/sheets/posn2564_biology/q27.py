"""Q27: a ripe embryo sac has eight nuclei in seven cells (ข)."""

PICTURE = {
    'ripe': 'ripe',
    'twice': 'four',
    'once': 'two',
    'start': 'one',
}
# stage: (nuclei, cells)
FACTS = {
    'one': (1, 1),
    'two': (2, 1),
    'four': (4, 1),
    'ripe': (8, 7),
}
WANTED = {
    'ripe': lambda f: f == (8, 7),
    'twice': lambda f: f[0] == 2 ** 2,
    'once': lambda f: f[0] == 2 ** 1,
    'start': lambda f: f[0] == 2 ** 0,
}


def solve(case='ripe', parts=('one', 'two', 'four', 'ripe')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ripe', parts=('one', 'two', 'four', 'ripe')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Three mitoses give the nuclei; two of them share the middle cell."""
    nuclei = 2 ** 3
    cells = nuclei - 1
    options = {"ก": (7, 8), "ข": (8, 7), "ค": (7, 7), "ง": (8, 8)}
    return [mark for mark, counts in options.items() if counts == (nuclei, cells)]


PARAMS = {"case": 'ripe', "parts": ('one', 'two', 'four', 'ripe')}
VARIANTS = [{"case": c, "parts": ('four', 'one', 'ripe', 'two')} for c in PICTURE if c != 'ripe']
ANSWER = solve(**PARAMS)
