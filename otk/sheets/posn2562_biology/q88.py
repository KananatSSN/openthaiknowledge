"""Q88: one diploid body holds at most two alleles of a gene, however many the population has (ก)."""

PICTURE = {
    'unlike': 'unlike',
    'alike': 'alike',
    'single': 'single',
    'triple': 'triple',
}
# cell: (copies of the gene, different alleles among them)
FACTS = {
    'unlike': (2, 2),
    'alike': (2, 1),
    'single': (1, 1),
    'triple': (3, 3),
}
WANTED = {
    'unlike': lambda f: f == (2, 2),
    'alike': lambda f: f == (2, 1),
    'single': lambda f: f[0] == 1,
    'triple': lambda f: f[1] > 2,
}


def solve(case='unlike', parts=('unlike', 'alike', 'single', 'triple')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='unlike', parts=('unlike', 'alike', 'single', 'triple')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """How many alleles one diploid body can and cannot hold."""
    copies = FACTS["unlike"][0]
    possible = set(range(1, copies + 1))
    claims = {"ก": any(n > 2 for n in possible), "ข": any(n < 2 for n in possible), "ค": True, "ง": True}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'unlike', "parts": ('unlike', 'alike', 'single', 'triple')}
VARIANTS = [{"case": c, "parts": ('single', 'unlike', 'triple', 'alike')} for c in PICTURE if c != 'unlike']
ANSWER = solve(**PARAMS)
