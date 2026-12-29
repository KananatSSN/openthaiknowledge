"""Q27: fruits whose respiration and ethylene surge while ripening include banana, mango and durian (ง)."""

PICTURE = {
    'banana': 'natural',
    'grape': 'never',
    'slow': 'delayed',
    'fast': 'gassed',
}
# fruit: day its respiration peaks (None: never)
FACTS = {
    'natural': 9,
    'never': None,
    'delayed': 15,
    'gassed': 4,
}
WANTED = {
    'banana': lambda f: f is not None and 5 < f < 12,
    'grape': lambda f: f is None,
    'slow': lambda f: f is not None and f >= 12,
    'fast': lambda f: f is not None and f <= 5,
}


def solve(case='banana', parts=('natural', 'never', 'delayed', 'gassed')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='banana', parts=('natural', 'never', 'delayed', 'gassed')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'banana', "parts": ('natural', 'never', 'delayed', 'gassed')}
VARIANTS = [{"case": c, "parts": ('delayed', 'natural', 'gassed', 'never')} for c in PICTURE if c != 'banana']
ANSWER = solve(**PARAMS)
