"""Q35: hearing travels in cranial nerve VIII (ง)."""

PICTURE = {
    'eight': 'hearing',
    'two': 'sight',
    'three': 'turn',
    'five': 'face',
}
# nerve: its number and what it carries
FACTS = {
    'sight': 'II carries sight from the retina',
    'turn': 'III moves the eye',
    'face': 'V feels the face',
    'hearing': 'VIII carries hearing and balance',
}
WANTED = {
    'eight': lambda f: f.split()[0] == "VIII",
    'two': lambda f: f.split()[0] == "II",
    'three': lambda f: f.split()[0] == "III",
    'five': lambda f: f.split()[0] == "V",
}


def solve(case='eight', parts=('sight', 'turn', 'face', 'hearing')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='eight', parts=('sight', 'turn', 'face', 'hearing')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Look the number of the hearing nerve up."""
    number = next(work.split()[0] for work in FACTS.values() if "hearing" in work)
    return [mark for mark, name in {"ก": "II", "ข": "III", "ค": "V", "ง": "VIII"}.items() if name == number]


PARAMS = {"case": 'eight', "parts": ('sight', 'turn', 'face', 'hearing')}
VARIANTS = [{"case": c, "parts": ('face', 'sight', 'hearing', 'turn')} for c in PICTURE if c != 'eight']
ANSWER = solve(**PARAMS)
