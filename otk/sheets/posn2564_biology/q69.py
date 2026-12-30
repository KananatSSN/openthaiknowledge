"""Q69: the arrow marks the notochord, from mesoderm like blood cells such as NK cells (ข)."""

PICTURE = {
    'rod': 'rod',
    'gut': 'gut',
    'tube': 'tube',
    'skin': 'skin',
}
# part: (germ layer, what it becomes)
FACTS = {
    'tube': ('ectoderm', 'brain and spinal cord'),
    'rod': ('mesoderm', 'rod that stiffens the back'),
    'gut': ('endoderm', 'lining of the gut'),
    'skin': ('ectoderm', 'outer skin'),
}
WANTED = {
    'rod': lambda f: f[0] == "mesoderm",
    'gut': lambda f: f[0] == "endoderm",
    'tube': lambda f: "brain" in f[1],
    'skin': lambda f: "skin" in f[1],
}


def solve(case='rod', parts=('tube', 'rod', 'gut', 'skin')):
    return parts.index(PICTURE[case]) + 1


def check(case='rod', parts=('tube', 'rod', 'gut', 'skin')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option from the same germ layer as the marked rod."""
    options = {"ก": "ectoderm", "ข": "mesoderm", "ค": "endoderm", "ง": "ectoderm"}      # glia, NK cell, pancreas, enamel
    return [mark for mark, layer in options.items() if layer == FACTS["rod"][0]]


PARAMS = {"case": 'rod', "parts": ('tube', 'rod', 'gut', 'skin')}
VARIANTS = [{"case": c, "parts": ('gut', 'tube', 'skin', 'rod')} for c in PICTURE if c != 'rod']
ANSWER = solve(**PARAMS)
