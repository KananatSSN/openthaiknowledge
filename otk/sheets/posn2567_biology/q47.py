"""Q47: taking back bicarbonate, not potassium, is what eases an acid blood (ค is wrong)."""

PICTURE = {
    'acid': 'acid_day',
    'ammonia': 'ammonium',
    'base': 'alkaline_day',
    'failure': 'failed',
}
# cell: (ion sent into the urine, ion sent into the blood)
FACTS = {
    'acid_day': ('H+', 'HCO3-'),
    'ammonium': ('NH4+', 'HCO3-'),
    'alkaline_day': ('HCO3-', 'H+'),
    'failed': (None, None),
}
WANTED = {
    'acid': lambda f: f[0] == "H+",
    'ammonia': lambda f: f[0] == "NH4+",
    'base': lambda f: f[0] == "HCO3-",
    'failure': lambda f: f[0] is None,
}


def solve(case='acid', parts=('acid_day', 'ammonium', 'alkaline_day', 'failed')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='acid', parts=('acid_day', 'ammonium', 'alkaline_day', 'failed')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'acid', "parts": ('acid_day', 'ammonium', 'alkaline_day', 'failed')}
VARIANTS = [{"case": c, "parts": ('alkaline_day', 'acid_day', 'failed', 'ammonium')} for c in PICTURE if c != 'acid']
ANSWER = solve(**PARAMS)
