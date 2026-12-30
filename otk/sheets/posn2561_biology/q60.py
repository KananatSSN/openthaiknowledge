"""Q60: every water-carrying cell is dead when it works, so it has no mitochondria (ค)."""

PICTURE = {
    'water': 'vessel',
    'sugar': 'sieve',
    'helper': 'companion',
    'prop': 'fibre',
}
# cell: (alive when working?, what it does)
FACTS = {
    'vessel': (False, 'carries water'),
    'sieve': (True, 'carries sugar'),
    'companion': (True, 'feeds the sugar pipe'),
    'fibre': (False, 'props the stem'),
}
WANTED = {
    'water': lambda f: "water" in f[1],
    'sugar': lambda f: f[1] == "carries sugar",
    'helper': lambda f: "feeds" in f[1],
    'prop': lambda f: "props" in f[1],
}


def solve(case='water', parts=('vessel', 'sieve', 'companion', 'fibre')):
    return parts.index(PICTURE[case]) + 1


def check(case='water', parts=('vessel', 'sieve', 'companion', 'fibre')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The true claim about plant pipes."""
    water = [alive for alive, job in FACTS.values() if job == "carries water"]
    sugar = [alive for alive, job in FACTS.values() if job == "carries sugar"]
    claims = {"ก": False, "ข": False, "ค": not any(water), "ง": not any(sugar)}  # both tissues mix living parenchyma with dead fibres
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'water', "parts": ('vessel', 'sieve', 'companion', 'fibre')}
VARIANTS = [{"case": c, "parts": ('companion', 'vessel', 'fibre', 'sieve')} for c in PICTURE if c != 'water']
ANSWER = solve(**PARAMS)
