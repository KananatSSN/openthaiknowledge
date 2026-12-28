"""Q80: creatinine is most concentrated in urine (ค). Protein stays in the plasma, HCO3- is taken back, and sodium exceeds
potassium in plasma."""

PICTURE = {
    'creatinine': 'creatinine',
    'protein': 'protein',
    'glucose': 'glucose',
    'sodium': 'sodium',
}
# substance: concentration in (plasma, filtrate, urine), plasma = 1
FACTS = {
    'protein': (1, 0, 0),
    'glucose': (1, 1, 0),
    'sodium': (1, 1, 0.9),
    'creatinine': (1, 1, 80),
}
WANTED = {
    'creatinine': lambda f: f[2] > 10,
    'protein': lambda f: f[1] == 0,
    'glucose': lambda f: f[1] == 1 and f[2] == 0,
    'sodium': lambda f: 0 < f[2] < 2,
}


def solve(case='creatinine', parts=('protein', 'glucose', 'sodium', 'creatinine')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='creatinine', parts=('protein', 'glucose', 'sodium', 'creatinine')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'creatinine', "parts": ('protein', 'glucose', 'sodium', 'creatinine')}
VARIANTS = [{"case": c, "parts": ('sodium', 'protein', 'creatinine', 'glucose')} for c in PICTURE if c != 'creatinine']
ANSWER = solve(**PARAMS)
