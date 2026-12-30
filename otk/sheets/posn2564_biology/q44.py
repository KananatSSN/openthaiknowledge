"""Q44: skin vessels narrow, the adrenal glands and the thyroid all answer to cold (ง)."""

PICTURE = {
    'skin': 'skin',
    'adrenal': 'adrenal',
    'thyroid': 'thyroid',
    'shiver': 'muscle',
}
# organ: what it does in the cold
FACTS = {
    'skin': 'vessels of the skin narrow',
    'adrenal': 'glands on the kidneys release epinephrine',
    'thyroid': 'gland in the neck releases thyroid hormone',
    'muscle': 'muscles shiver',
}
WANTED = {
    'skin': lambda f: "narrow" in f,
    'adrenal': lambda f: "epinephrine" in f,
    'thyroid': lambda f: "thyroid" in f,
    'shiver': lambda f: "shiver" in f,
}


def solve(case='skin', parts=('skin', 'adrenal', 'thyroid', 'muscle')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='skin', parts=('skin', 'adrenal', 'thyroid', 'muscle')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which of the three answers to cold are real, and the option that lists them."""
    true = {n for n, part in {1: "skin", 2: "adrenal", 3: "thyroid"}.items() if part in FACTS}
    return [mark for mark, said in {"ก": {1, 2}, "ข": {2, 3}, "ค": {1, 3}, "ง": {1, 2, 3}}.items() if said == true]


PARAMS = {"case": 'skin', "parts": ('skin', 'adrenal', 'thyroid', 'muscle')}
VARIANTS = [{"case": c, "parts": ('thyroid', 'skin', 'muscle', 'adrenal')} for c in PICTURE if c != 'skin']
ANSWER = solve(**PARAMS)
