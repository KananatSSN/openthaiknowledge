"""Q34: sympathetic nerves make the adrenal gland release epinephrine and norepinephrine (ง)."""

PICTURE = {
    'alarm': 'adrenal',
    'eye': 'pupil',
    'slow': 'heart',
    'meal': 'bile',
}
# organ: which nerves act and what follows
FACTS = {
    'adrenal': 'sympathetic: sends out epinephrine',
    'pupil': 'parasympathetic: pupil narrows',
    'heart': 'parasympathetic: beat slows',
    'bile': 'parasympathetic: gall bladder squeezes',
}
WANTED = {
    'alarm': lambda f: f.startswith("sympathetic"),
    'eye': lambda f: "pupil" in f,
    'slow': lambda f: "beat" in f,
    'meal': lambda f: "gall" in f,
}


def solve(case='alarm', parts=('adrenal', 'pupil', 'heart', 'bile')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='alarm', parts=('adrenal', 'pupil', 'heart', 'bile')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'alarm', "parts": ('adrenal', 'pupil', 'heart', 'bile')}
VARIANTS = [{"case": c, "parts": ('heart', 'adrenal', 'bile', 'pupil')} for c in PICTURE if c != 'alarm']
ANSWER = solve(**PARAMS)
