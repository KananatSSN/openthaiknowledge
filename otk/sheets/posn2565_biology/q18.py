"""Q18: acid in the fluid around the brain excites the medulla, which speeds breathing (ข)."""

PICTURE = {
    'acid': 'medulla',
    'artery': 'carotid',
    'rhythm': 'pons',
    'muscle': 'diaphragm',
}
# part: its work
FACTS = {
    'medulla': "feels acid in the brain's own fluid",
    'pons': 'smooths the rhythm',
    'carotid': 'feels blood gases in an artery',
    'diaphragm': 'muscle that pulls air in',
}
WANTED = {
    'acid': lambda f: "acid" in f,
    'artery': lambda f: "artery" in f,
    'rhythm': lambda f: "rhythm" in f,
    'muscle': lambda f: "muscle" in f,
}


def solve(case='acid', parts=('medulla', 'pons', 'carotid', 'diaphragm')):
    return parts.index(PICTURE[case]) + 1


def check(case='acid', parts=('medulla', 'pons', 'carotid', 'diaphragm')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'acid', "parts": ('medulla', 'pons', 'carotid', 'diaphragm')}
VARIANTS = [{"case": c, "parts": ('carotid', 'medulla', 'diaphragm', 'pons')} for c in PICTURE if c != 'acid']
ANSWER = solve(**PARAMS)
