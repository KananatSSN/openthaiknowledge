"""Q61: every cell of the food tissue has a first wall; its fibres are dead and thick-walled (ข)."""

PICTURE = {
    'dead': 'fibre',
    'sugar': 'sieve',
    'helper': 'companion',
    'store': 'store',
}
# cell: (alive when ripe, thick second wall, what it does)
FACTS = {
    'sieve': (True, False, 'carries sugar'),
    'companion': (True, False, 'loads and feeds its neighbour'),
    'fibre': (False, True, 'gives strength'),
    'store': (True, False, 'stores food'),
}
WANTED = {
    'dead': lambda f: not f[0],
    'sugar': lambda f: "carries" in f[2],
    'helper': lambda f: "neighbour" in f[2],
    'store': lambda f: "stores" in f[2],
}


def solve(case='dead', parts=('sieve', 'companion', 'fibre', 'store')):
    return parts.index(PICTURE[case]) + 1


def check(case='dead', parts=('sieve', 'companion', 'fibre', 'store')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Claims about every cell of the tissue."""
    alive, second = [f[0] for f in FACTS.values()], [f[1] for f in FACTS.values()]
    first = [True] * len(FACTS)                             # every plant cell lays one down
    claims = {"ก": all(second), "ข": all(first), "ค": not any(alive), "ง": all(alive)}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'dead', "parts": ('sieve', 'companion', 'fibre', 'store')}
VARIANTS = [{"case": c, "parts": ('fibre', 'sieve', 'store', 'companion')} for c in PICTURE if c != 'dead']
ANSWER = solve(**PARAMS)
