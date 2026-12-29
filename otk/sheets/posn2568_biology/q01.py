"""Q1: a result must be reported as found, even when it goes against the hypothesis (ค)."""

PICTURE = {
    'as_found': 'honest',
    'left_out': 'dropped',
    'changed': 'altered',
    'made_up': 'invented',
}
# report: (points left out, points changed, points added) against the notebook
FACTS = {
    'honest': (0, 0, 0),
    'dropped': (1, 0, 0),
    'altered': (0, 1, 0),
    'invented': (0, 0, 2),
}
WANTED = {
    'as_found': lambda f: sum(f) == 0,
    'left_out': lambda f: f[0] > 0,
    'changed': lambda f: f[1] > 0,
    'made_up': lambda f: f[2] > 0,
}


def solve(case='as_found', parts=('honest', 'dropped', 'altered', 'invented')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='as_found', parts=('honest', 'dropped', 'altered', 'invented')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'as_found', "parts": ('honest', 'dropped', 'altered', 'invented')}
VARIANTS = [{"case": c, "parts": ('altered', 'honest', 'invented', 'dropped')} for c in PICTURE if c != 'as_found']
ANSWER = solve(**PARAMS)
