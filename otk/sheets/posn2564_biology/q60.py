"""Q60: every cell of the water tissue has a first wall; some are alive and lack the second (ข)."""

PICTURE = {
    'alive': 'store',
    'wide': 'vessel',
    'narrow': 'tracheid',
    'support': 'fibre',
}
# cell: (alive when ripe, what it does)
FACTS = {
    'vessel': (False, 'wide pipe'),
    'tracheid': (False, 'narrow pipe with tapered ends'),
    'fibre': (False, 'thick-walled support'),
    'store': (True, 'stores food'),
}
WANTED = {
    'alive': lambda f: f[0],
    'wide': lambda f: "wide" in f[1],
    'narrow': lambda f: "tapered" in f[1],
    'support': lambda f: "support" in f[1],
}


def solve(case='alive', parts=('vessel', 'tracheid', 'fibre', 'store')):
    return parts.index(PICTURE[case]) + 1


def check(case='alive', parts=('vessel', 'tracheid', 'fibre', 'store')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Claims about every cell of the tissue."""
    alive = [living for living, _ in FACTS.values()]
    first_wall = [True] * len(FACTS)                    # every plant cell lays one down
    second_wall = [not living for living in alive]      # the storing cells need not have it
    claims = {"ก": all(second_wall), "ข": all(first_wall), "ค": not any(alive), "ง": all(alive)}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'alive', "parts": ('vessel', 'tracheid', 'fibre', 'store')}
VARIANTS = [{"case": c, "parts": ('fibre', 'vessel', 'store', 'tracheid')} for c in PICTURE if c != 'alive']
ANSWER = solve(**PARAMS)
