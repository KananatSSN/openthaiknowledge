"""Q60: abscisic acid is plentiful in leaves about to fall, in wilted leaves and in dormant seeds: A, B and E (ง)."""

PICTURE = {
    'most aba': 'driest',
    'rising': 'drying',
    'falling': 'recovering',
    'low': 'watered',
}
# stage: (days since the last watering, ABA is rising: 1, falling: -1, steady: 0)
FACTS = {
    'watered': (0, 0),
    'drying': (2, 1),
    'driest': (5, 0),
    'recovering': (0, -1),
}
WANTED = {
    'most aba': lambda f: f[0] == max(g[0] for g in FACTS.values()),
    'rising': lambda f: f[1] > 0,
    'falling': lambda f: f[1] < 0,
    'low': lambda f: f == (0, 0),
}


def solve(case='most aba', parts=('watered', 'drying', 'driest', 'recovering')):
    return parts.index(PICTURE[case]) + 1


def check(case='most aba', parts=('watered', 'drying', 'driest', 'recovering')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The parts rich in abscisic acid: ageing, drying or resting ones."""
    rich = {"A": True, "B": True, "C": False, "D": False, "E": True}
    options = {"ก": "AB", "ข": "CDE", "ค": "ABC", "ง": "ABE"}
    return [option for option, letters in options.items() if set(letters) == {k for k, ok in rich.items() if ok}]


PARAMS = {"case": 'most aba', "parts": ('watered', 'drying', 'driest', 'recovering')}
VARIANTS = [{"case": c, "parts": ('driest', 'watered', 'recovering', 'drying')} for c in PICTURE if c != 'most aba']
ANSWER = solve(**PARAMS)
