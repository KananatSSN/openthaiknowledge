"""Q8: DNA in one cell stays doubled until the cell splits in two (ข)."""

PICTURE = {
    'parting': 'parting',
    'daughter': 'daughter',
    'copying': 'copying',
    'young': 'young',
}
# point: (DNA in one cell, what the cell is doing)
FACTS = {
    'young': (2, 'growing'),
    'copying': (3, 'copying its DNA'),
    'parting': (4, 'chromatids move to the poles'),
    'daughter': (2, 'just split from its sister'),
}
WANTED = {
    'parting': lambda f: "poles" in f[1],
    'daughter': lambda f: "split" in f[1],
    'copying': lambda f: "copying" in f[1],
    'young': lambda f: f[1] == "growing",
}


def solve(case='parting', parts=('young', 'copying', 'parting', 'daughter')):
    return parts.index(PICTURE[case]) + 1


def check(case='parting', parts=('young', 'copying', 'parting', 'daughter')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """DNA per cell in prometaphase, metaphase, anaphase and after the split."""
    whole, half = FACTS["parting"][0], FACTS["daughter"][0]
    a, b, c, d = whole, whole, whole, half
    claims = {"ก": d > c == b == a, "ข": a == b == c > d, "ค": c > a == b > d, "ง": a == b == c == d}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'parting', "parts": ('young', 'copying', 'parting', 'daughter')}
VARIANTS = [{"case": c, "parts": ('parting', 'young', 'daughter', 'copying')} for c in PICTURE if c != 'parting']
ANSWER = solve(**PARAMS)
