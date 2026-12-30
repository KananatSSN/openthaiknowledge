"""Q41: Monera are prokaryotes, so calling them one-celled eukaryotes is wrong (ค)."""

PICTURE = {
    'eukaryote': 'yeast',
    'no_wall': 'bare',
    'green': 'green',
    'rod': 'rod',
}
# cell: (has a nucleus?, has a wall?, has folded green membranes?)
FACTS = {
    'yeast': (True, True, False),
    'bare': (False, False, False),
    'green': (False, True, True),
    'rod': (False, True, False),
}
WANTED = {
    'eukaryote': lambda f: f[0],
    'no_wall': lambda f: not f[1],
    'green': lambda f: f[2],
    'rod': lambda f: f == (False, True, False),
}


def solve(case='eukaryote', parts=('yeast', 'bare', 'green', 'rod')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='eukaryote', parts=('yeast', 'bare', 'green', 'rod')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The false claim about Monera."""
    monera = [f for f in FACTS.values() if not f[0]]
    claims = {"ก": any(not f[1] for f in monera), "ข": not any(f[0] for f in monera), "ค": any(f[0] for f in monera), "ง": any(f[2] for f in monera)}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'eukaryote', "parts": ('yeast', 'bare', 'green', 'rod')}
VARIANTS = [{"case": c, "parts": ('green', 'yeast', 'rod', 'bare')} for c in PICTURE if c != 'eukaryote']
ANSWER = solve(**PARAMS)
