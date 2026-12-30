"""Q10: peptone and soy milk give the same amino acids, but soy milk takes longer to digest (ก)."""

PICTURE = {
    'longest': 'soy',
    'ready': 'single',
    'partly': 'peptone',
    'galactose': 'milk',
}
# drink: (kind of piece, pieces in one molecule)
FACTS = {
    'soy': ('amino acid', 24),
    'peptone': ('amino acid', 4),
    'single': ('amino acid', 1),
    'milk': ('sugar', 2),
}
WANTED = {
    'longest': lambda f: f[1] > 20,
    'ready': lambda f: f[1] == 1,
    'partly': lambda f: f[0] == "amino acid" and 1 < f[1] < 20,
    'galactose': lambda f: f[0] == "sugar",
}


def solve(case='longest', parts=('soy', 'peptone', 'single', 'milk')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='longest', parts=('soy', 'peptone', 'single', 'milk')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """True comparisons of a peptone drink with soy milk."""
    peptone, soy = FACTS["peptone"], FACTS["soy"]
    claims = {"ก": peptone[0] == soy[0] and soy[1] > peptone[1],
              "ข": "sugar" in (peptone[0], soy[0]), "ค": False,  # protein gives neither fatty acids nor sterols
              "ง": peptone[1] == 1}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'longest', "parts": ('soy', 'peptone', 'single', 'milk')}
VARIANTS = [{"case": c, "parts": ('single', 'soy', 'milk', 'peptone')} for c in PICTURE if c != 'longest']
ANSWER = solve(**PARAMS)
