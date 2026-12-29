"""Q2: IL-2 is the only variable set by the experimenter, and the untreated well is the control the hypothesis is tested against (ง)."""

PICTURE = {
    'fair': 'fair',
    'no_control': 'no_control',
    'time': 'time_differs',
    'heat': 'heat_differs',
}
# trial: (IL-2 differs, temperature differs, time differs)
FACTS = {
    'fair': (True, False, False),
    'no_control': (False, False, False),
    'time_differs': (True, False, True),
    'heat_differs': (True, True, False),
}
WANTED = {
    'fair': lambda f: f == (True, False, False),
    'no_control': lambda f: not f[0],
    'time': lambda f: f[2],
    'heat': lambda f: f[1],
}


def solve(case='fair', parts=('fair', 'no_control', 'time_differs', 'heat_differs')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fair', parts=('fair', 'no_control', 'time_differs', 'heat_differs')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'fair', "parts": ('fair', 'no_control', 'time_differs', 'heat_differs')}
VARIANTS = [{"case": c, "parts": ('time_differs', 'fair', 'heat_differs', 'no_control')} for c in PICTURE if c != 'fair']
ANSWER = solve(**PARAMS)
