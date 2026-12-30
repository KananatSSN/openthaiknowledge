"""Q12: strong urea draws water from the root hair first, then from the cell beside it (ง)."""

PICTURE = {
    'later': 'later',
    'watered': 'watered',
    'first': 'first',
    'last': 'last',
}
# picture: vacuole size in %, (root-hair cell, the cell beside it)
FACTS = {
    'watered': (100, 100),
    'first': (52, 100),
    'later': (30, 62),
    'last': (16, 16),
}
WANTED = {
    'later': lambda f: f[0] < f[1] < 100,
    'watered': lambda f: f == (100, 100),
    'first': lambda f: f[0] < 100 == f[1],
    'last': lambda f: f[0] == f[1] < 100,
}


def solve(case='later', parts=('watered', 'first', 'later', 'last')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='later', parts=('watered', 'first', 'later', 'last')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What happens to vacuoles A and B after 10% urea."""
    (a0, b0), (a1, b1) = FACTS["watered"], FACTS["later"]
    claims = {"ก": a1 > a0 and b1 > b0, "ข": a1 > a0 and b1 > b0, "ค": a1 == a0 and b1 == b0, "ง": a1 < a0 and b1 < b0 and a1 < b1}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'later', "parts": ('watered', 'first', 'later', 'last')}
VARIANTS = [{"case": c, "parts": ('later', 'watered', 'last', 'first')} for c in PICTURE if c != 'later']
ANSWER = solve(**PARAMS)
