"""Q82: asking what a call is good for asks about its ultimate cause (ข)."""

PICTURE = {
    'benefit': 'offspring',
    'history': 'family_tree',
    'engine': 'brain',
    'growing': 'tutor',
}
# study: (kind of cause, question asked)
FACTS = {
    'brain': ('proximate', 'mechanism'),
    'tutor': ('proximate', 'development'),
    'offspring': ('ultimate', 'benefit'),
    'family_tree': ('ultimate', 'history'),
}
WANTED = {
    'benefit': lambda f: f == ("ultimate", "benefit"),
    'history': lambda f: f == ("ultimate", "history"),
    'engine': lambda f: f == ("proximate", "mechanism"),
    'growing': lambda f: f == ("proximate", "development"),
}


def solve(case='benefit', parts=('brain', 'tutor', 'offspring', 'family_tree')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='benefit', parts=('brain', 'tutor', 'offspring', 'family_tree')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'benefit', "parts": ('brain', 'tutor', 'offspring', 'family_tree')}
VARIANTS = [{"case": c, "parts": ('offspring', 'brain', 'family_tree', 'tutor')} for c in PICTURE if c != 'benefit']
ANSWER = solve(**PARAMS)
