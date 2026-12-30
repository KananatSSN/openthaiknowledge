"""Q64: a sperm that cannot digest the zona pellucida lacks a working acrosome (ง)."""

PICTURE = {
    'capless': 'capless',
    'powerless': 'powerless',
    'tailless': 'tailless',
    'whole': 'whole',
}
# sperm: (has a cap, has mitochondria, has a tail)
FACTS = {
    'whole': (True, True, True),
    'capless': (False, True, True),
    'powerless': (True, False, True),
    'tailless': (True, True, False),
}
WANTED = {
    'capless': lambda f: not f[0],
    'powerless': lambda f: not f[1],
    'tailless': lambda f: not f[2],
    'whole': lambda f: all(f),
}


def solve(case='capless', parts=('whole', 'capless', 'powerless', 'tailless')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='capless', parts=('whole', 'capless', 'powerless', 'tailless')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which missing part leaves the coat undigested though the sperm swims."""
    stuck = [name for name, (cap, power, tail) in FACTS.items() if power and tail and not cap]
    assert stuck == ["capless"]
    options = {"ก": "tail", "ข": "centrosome", "ค": "mitochondria", "ง": "cap"}
    return [mark for mark, part in options.items() if part == "cap"]


PARAMS = {"case": 'capless', "parts": ('whole', 'capless', 'powerless', 'tailless')}
VARIANTS = [{"case": c, "parts": ('powerless', 'whole', 'tailless', 'capless')} for c in PICTURE if c != 'capless']
ANSWER = solve(**PARAMS)
