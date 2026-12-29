"""Q3: glycolysis gives off no carbon dioxide; decarboxylation comes later (ค)."""

PICTURE = {
    'later': 'release',
    'direct': 'earn',
    'redox': 'oxidise',
    'invest': 'spend',
}
# step: (in glycolysis, what marks it)
FACTS = {
    'spend': (True, 'ATP used'),
    'oxidise': (True, 'NADH made'),
    'earn': (True, 'ATP made'),
    'release': (False, 'carbon dioxide lost'),
}
WANTED = {
    'later': lambda f: not f[0],
    'direct': lambda f: f[1] == "ATP made",
    'redox': lambda f: f[1] == "NADH made",
    'invest': lambda f: f[1] == "ATP used",
}


def solve(case='later', parts=('spend', 'oxidise', 'earn', 'release')):
    return parts.index(PICTURE[case]) + 1


def check(case='later', parts=('spend', 'oxidise', 'earn', 'release')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'later', "parts": ('spend', 'oxidise', 'earn', 'release')}
VARIANTS = [{"case": c, "parts": ('earn', 'spend', 'release', 'oxidise')} for c in PICTURE if c != 'later']
ANSWER = solve(**PARAMS)
