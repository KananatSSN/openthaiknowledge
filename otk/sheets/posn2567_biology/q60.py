"""Q60: phloem sap holds sucrose above all (ข)."""

PICTURE = {
    'food': 'phloem',
    'minerals': 'xylem',
    'stored': 'tuber_cell',
    'sweet': 'nectar',
}
# place: what it holds most of, besides water
FACTS = {
    'phloem': 'sucrose',
    'xylem': 'mineral ions',
    'tuber_cell': 'starch',
    'nectar': 'glucose and fructose',
}
WANTED = {
    'food': lambda f: f == "sucrose",
    'minerals': lambda f: f == "mineral ions",
    'stored': lambda f: f == "starch",
    'sweet': lambda f: f == "glucose and fructose",
}


def solve(case='food', parts=('phloem', 'xylem', 'tuber_cell', 'nectar')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='food', parts=('phloem', 'xylem', 'tuber_cell', 'nectar')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'food', "parts": ('phloem', 'xylem', 'tuber_cell', 'nectar')}
VARIANTS = [{"case": c, "parts": ('tuber_cell', 'phloem', 'nectar', 'xylem')} for c in PICTURE if c != 'food']
ANSWER = solve(**PARAMS)
