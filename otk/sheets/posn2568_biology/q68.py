"""Q68: the sympathetic fibre at the organ releases norepinephrine (C), not the acetylcholine of A and B (ข is wrong)."""

PICTURE = {
    'rest': 'parasympathetic',
    'alert': 'sympathetic',
    'gland': 'adrenal',
    'will': 'somatic',
}
# route: transmitters on the way to the organ
FACTS = {
    'somatic': ('ACh',),
    'sympathetic': ('ACh', 'NE'),
    'adrenal': ('ACh', 'E'),
    'parasympathetic': ('ACh', 'ACh'),
}
WANTED = {
    'rest': lambda f: f == ("ACh", "ACh"),
    'alert': lambda f: f[-1] == "NE",
    'gland': lambda f: f[-1] == "E",
    'will': lambda f: len(f) == 1,
}


def solve(case='rest', parts=('somatic', 'sympathetic', 'adrenal', 'parasympathetic')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rest', parts=('somatic', 'sympathetic', 'adrenal', 'parasympathetic')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'rest', "parts": ('somatic', 'sympathetic', 'adrenal', 'parasympathetic')}
VARIANTS = [{"case": c, "parts": ('adrenal', 'somatic', 'parasympathetic', 'sympathetic')} for c in PICTURE if c != 'rest']
ANSWER = solve(**PARAMS)
