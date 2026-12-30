"""Q30: the collecting duct is the target of antidiuretic hormone (ง)."""

PICTURE = {
    'adh': 'collecting',
    'thick': 'thick',
    'glucose': 'first',
    'filter': 'knot',
}
# part: what it does
FACTS = {
    'collecting': 'lets water out when ADH arrives',
    'thick': 'pumps salt out but holds its water',
    'first': 'takes back all the glucose',
    'knot': 'filters the blood',
}
WANTED = {
    'adh': lambda f: "ADH" in f,
    'thick': lambda f: "holds its water" in f,
    'glucose': lambda f: "glucose" in f,
    'filter': lambda f: "filters" in f,
}


def solve(case='adh', parts=('collecting', 'thick', 'first', 'knot')):
    return parts.index(PICTURE[case]) + 1


def check(case='adh', parts=('collecting', 'thick', 'first', 'knot')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """True claims about the paper's nephron: 3 glomerulus, 5 first tubule, 7 collecting duct, 8 thick limb."""
    claims = {"ก": False,  # the glomerulus filters and takes nothing back
              "ข": "holds its water" not in FACTS["thick"], "ค": False,  # protein is not filtered in health
              "ง": "ADH" in FACTS["collecting"]}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'adh', "parts": ('collecting', 'thick', 'first', 'knot')}
VARIANTS = [{"case": c, "parts": ('first', 'collecting', 'knot', 'thick')} for c in PICTURE if c != 'adh']
ANSWER = solve(**PARAMS)
