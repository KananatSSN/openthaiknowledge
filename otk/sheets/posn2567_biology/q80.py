"""Q80: anthers are cut from P plants; F1 plants are left to self (ข does not match)."""

PICTURE = {
    'anthers': 'cutting',
    'cross': 'dusting',
    'own': 'selfing',
    'ratio': 'counting',
}
# step: (order, plants worked on)
FACTS = {
    'cutting': (1, 'P'),
    'dusting': (2, 'P'),
    'selfing': (3, 'F1'),
    'counting': (4, 'F2'),
}
WANTED = {
    'anthers': lambda f: f[0] == 1,
    'cross': lambda f: f[0] == 2,
    'own': lambda f: f[1] == "F1",
    'ratio': lambda f: f[1] == "F2",
}


def solve(case='anthers', parts=('cutting', 'dusting', 'selfing', 'counting')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='anthers', parts=('cutting', 'dusting', 'selfing', 'counting')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'anthers', "parts": ('cutting', 'dusting', 'selfing', 'counting')}
VARIANTS = [{"case": c, "parts": ('selfing', 'cutting', 'counting', 'dusting')} for c in PICTURE if c != 'anthers']
ANSWER = solve(**PARAMS)
