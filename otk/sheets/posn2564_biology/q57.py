"""Q57: the first carbohydrate made is the three-carbon sugar 3-PGAL (ข)."""

PICTURE = {
    'sugar': 'gal',
    'acid': 'pga',
    'taker': 'rubp',
    'six': 'glucose',
}
# substance: (carbons, what it is)
FACTS = {
    'rubp': (5, 'takes up carbon dioxide'),
    'pga': (3, 'first thing made from carbon dioxide'),
    'gal': (3, 'first sugar made, leaves the cycle'),
    'glucose': (6, 'built later from two three-carbon sugars'),
}
WANTED = {
    'sugar': lambda f: "first sugar" in f[1],
    'acid': lambda f: "first thing" in f[1],
    'taker': lambda f: f[0] == 5,
    'six': lambda f: f[0] == 6,
}


def solve(case='sugar', parts=('rubp', 'pga', 'gal', 'glucose')):
    return parts.index(PICTURE[case]) + 1


def check(case='sugar', parts=('rubp', 'pga', 'gal', 'glucose')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option that is the first sugar to leave the cycle."""
    options = {"ก": "pga", "ข": "gal", "ค": "glucose", "ง": "starch"}
    return [mark for mark, name in options.items() if "first sugar" in FACTS.get(name, (0, ""))[1]]


PARAMS = {"case": 'sugar', "parts": ('rubp', 'pga', 'gal', 'glucose')}
VARIANTS = [{"case": c, "parts": ('gal', 'rubp', 'glucose', 'pga')} for c in PICTURE if c != 'sugar']
ANSWER = solve(**PARAMS)
