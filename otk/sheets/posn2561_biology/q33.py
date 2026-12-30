"""Q33: a neuron has one axon, so ten arms mean nine dendrites (ข)."""

PICTURE = {
    'ten': 'many',
    'five': 'few',
    'two': 'two',
    'stalk': 'stalk',
}
# neuron: (axons, dendrites, does one stalk split in two?)
FACTS = {
    'many': (1, 9, False),
    'few': (1, 4, False),
    'two': (1, 1, False),
    'stalk': (1, 1, True),
}
WANTED = {
    'ten': lambda f: f[0] + f[1] == 10,
    'five': lambda f: f[1] == 4,
    'two': lambda f: f[1] == 1 and not f[2],
    'stalk': lambda f: f[2],
}


def solve(case='ten', parts=('many', 'few', 'two', 'stalk')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ten', parts=('many', 'few', 'two', 'stalk')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Axons and dendrites of a neuron with ten arms."""
    axons = {row[0] for row in FACTS.values()}
    assert axons == {1}
    rows = {"ก": (5, 5), "ข": (1, 9), "ค": (9, 1)}
    return [mark for mark, (axon, dendrites) in rows.items() if axon in axons and axon + dendrites == 10]


PARAMS = {"case": 'ten', "parts": ('many', 'few', 'two', 'stalk')}
VARIANTS = [{"case": c, "parts": ('two', 'many', 'stalk', 'few')} for c in PICTURE if c != 'ten']
ANSWER = solve(**PARAMS)
