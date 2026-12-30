"""Q63: phloem carries sugar mainly as sucrose (ข)."""

PICTURE = {
    'phloem': 'phloem',
    'xylem': 'xylem',
    'barley': 'barley',
    'fruit': 'fruit',
}
# juice: sugars found
FACTS = {
    'phloem': ('sucrose',),
    'fruit': ('sucrose', 'glucose', 'fructose'),
    'barley': ('maltose', 'glucose'),
    'xylem': (),
}
WANTED = {
    'phloem': lambda f: f == ("sucrose",),
    'xylem': lambda f: not f,
    'barley': lambda f: "maltose" in f,
    'fruit': lambda f: "fructose" in f,
}


def solve(case='phloem', parts=('phloem', 'fruit', 'barley', 'xylem')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='phloem', parts=('phloem', 'fruit', 'barley', 'xylem')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Read the one sugar of the phloem lane."""
    options = {"ก": "glucose", "ข": "sucrose", "ค": "fructose", "ง": "maltose"}
    return [mark for mark, sugar in options.items() if FACTS["phloem"] == (sugar,)]


PARAMS = {"case": 'phloem', "parts": ('phloem', 'fruit', 'barley', 'xylem')}
VARIANTS = [{"case": c, "parts": ('barley', 'phloem', 'xylem', 'fruit')} for c in PICTURE if c != 'phloem']
ANSWER = solve(**PARAMS)
