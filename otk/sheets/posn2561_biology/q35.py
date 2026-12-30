"""Q35: closing sodium channels makes the spike lower (ก)."""

PICTURE = {
    'lower': 'less_sodium',
    'longer': 'no_potassium',
    'deeper': 'more_potassium',
    'none': 'no_sodium',
}
# drug: (peak in mV, lowest point after it in mV, how long the spike lasts in ms)
FACTS = {
    'less_sodium': (0, -80, 1),
    'no_potassium': (35, -70, 3),
    'more_potassium': (35, -95, 1),
    'no_sodium': (-55, -70, 0),
}
WANTED = {
    'lower': lambda f: -40 < f[0] < 35,
    'longer': lambda f: f[2] > 2,
    'deeper': lambda f: f[1] < -90,
    'none': lambda f: f[0] < -40,
}


def solve(case='lower', parts=('less_sodium', 'no_potassium', 'more_potassium', 'no_sodium')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='lower', parts=('less_sodium', 'no_potassium', 'more_potassium', 'no_sodium')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The action that lowers the peak of the spike."""
    usual = 35
    effect = {"ก": FACTS["less_sodium"][0], "ข": FACTS["no_potassium"][0], "ค": usual, "ง": usual}  # one spike barely needs the pump
    return [mark for mark, peak in effect.items() if peak < usual]


PARAMS = {"case": 'lower', "parts": ('less_sodium', 'no_potassium', 'more_potassium', 'no_sodium')}
VARIANTS = [{"case": c, "parts": ('more_potassium', 'less_sodium', 'no_sodium', 'no_potassium')} for c in PICTURE if c != 'lower']
ANSWER = solve(**PARAMS)
