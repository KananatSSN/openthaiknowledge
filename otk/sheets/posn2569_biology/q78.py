"""Q78: blocking the sodium-glucose cotransporter leaves glucose in the urine and changes neither albumin nor creatinine (ก)."""

PICTURE = {
    'drug': 'part_taken_back',
    'glucose': 'all_taken_back',
    'albumin': 'not_filtered',
    'creatinine': 'none_taken_back',
}
# substance: (dots filtered, dots taken back)
FACTS = {
    'not_filtered': (0, 0),
    'all_taken_back': (4, 4),
    'part_taken_back': (4, 2),
    'none_taken_back': (4, 0),
}
WANTED = {
    'drug': lambda f: 0 < f[1] < f[0],
    'glucose': lambda f: f[0] == f[1] > 0,
    'albumin': lambda f: f[0] == 0,
    'creatinine': lambda f: f[0] > 0 == f[1],
}


def solve(case='drug', parts=('not_filtered', 'all_taken_back', 'part_taken_back', 'none_taken_back')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='drug', parts=('not_filtered', 'all_taken_back', 'part_taken_back', 'none_taken_back')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Albumin, glucose and creatinine in urine once SGLT is blocked: more (1) or the same (0)."""
    urine = {name: got - back for name, (got, back) in FACTS.items()}
    change = (0, int(urine["part_taken_back"] > urine["all_taken_back"]), 0)
    options = {"ก": (0, 1, 0), "ข": (0, 1, 1), "ค": (1, 1, 0), "ง": (0, 0, 1)}
    return [option for option, printed in options.items() if printed == change]


PARAMS = {"case": 'drug', "parts": ('not_filtered', 'all_taken_back', 'part_taken_back', 'none_taken_back')}
VARIANTS = [{"case": c, "parts": ('part_taken_back', 'not_filtered', 'none_taken_back', 'all_taken_back')} for c in PICTURE if c != 'drug']
ANSWER = solve(**PARAMS)
