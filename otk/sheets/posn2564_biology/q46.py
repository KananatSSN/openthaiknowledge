"""Q46: potassium leads inside cells, sodium and chloride outside (ง)."""

PICTURE = {
    'potassium': 'potassium',
    'sodium': 'sodium',
    'chloride': 'chloride',
    'protein': 'protein',
}
# substance: (charge, mmol per litre inside a cell, outside it)
FACTS = {
    'potassium': ('+', 140, 4),
    'sodium': ('+', 12, 145),
    'chloride': ('−', 8, 110),
    'protein': ('−', 60, 2),
}
WANTED = {
    'potassium': lambda f: f[0] == "+" and f[1] > f[2],
    'sodium': lambda f: f[0] == "+" and f[1] < f[2],
    'chloride': lambda f: f[0] != "+" and f[1] < f[2],
    'protein': lambda f: f[0] != "+" and f[1] > f[2],
}


def solve(case='potassium', parts=('potassium', 'sodium', 'chloride', 'protein')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='potassium', parts=('potassium', 'sodium', 'chloride', 'protein')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Find the leading ions from the table, then the option that lists the true statements."""
    ions = {name: row for name, row in FACTS.items() if name != "protein"}
    top = lambda sign, side: max((n for n, row in ions.items() if (row[0] == "+") == sign), key=lambda n: ions[n][side])
    true = {n for n, holds in {1: top(True, 1) == "potassium", 2: top(True, 2) == "sodium", 3: top(False, 2) == "chloride"}.items() if holds}
    return [mark for mark, said in {"ก": {1, 2}, "ข": {2, 3}, "ค": {1, 3}, "ง": {1, 2, 3}}.items() if said == true]


PARAMS = {"case": 'potassium', "parts": ('potassium', 'sodium', 'chloride', 'protein')}
VARIANTS = [{"case": c, "parts": ('chloride', 'potassium', 'protein', 'sodium')} for c in PICTURE if c != 'potassium']
ANSWER = solve(**PARAMS)
