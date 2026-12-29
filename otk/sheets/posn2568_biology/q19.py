"""Q19: endosperm is 3n = 30, so n = 10 and a megasporocyte in prophase I holds 10 bivalents, not 20 (ค is the wrong statement)."""

PICTURE = {
    'pairs': 'megasporocyte',
    'triple': 'endosperm',
    'body': 'root_tip',
    'half': 'microspore',
}
# cell of a plant with n = 5: (chromosomes, bivalents)
FACTS = {
    'root_tip': (10, 0),
    'endosperm': (15, 0),
    'megasporocyte': (10, 5),
    'microspore': (5, 0),
}
WANTED = {
    'pairs': lambda f: f[1] == 5,
    'triple': lambda f: f[0] == 15,
    'body': lambda f: f == (10, 0),
    'half': lambda f: f[0] == 5,
}


def solve(case='pairs', parts=('root_tip', 'endosperm', 'megasporocyte', 'microspore')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pairs', parts=('root_tip', 'endosperm', 'megasporocyte', 'microspore')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper(endosperm=30):
    """The option that is not true when endosperm in metaphase holds ``endosperm`` chromosomes."""
    n = endosperm // 3
    claims = {"ก": 2 * n == 20, "ข": 2 * n == 20, "ค": n == 20, "ง": 2 * n == 20}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'pairs', "parts": ('root_tip', 'endosperm', 'megasporocyte', 'microspore')}
VARIANTS = [{"case": c, "parts": ('megasporocyte', 'root_tip', 'microspore', 'endosperm')} for c in PICTURE if c != 'pairs']
ANSWER = solve(**PARAMS)
