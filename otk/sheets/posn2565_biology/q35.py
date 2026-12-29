"""Q35: the seventh cranial nerve carries taste from the tongue's taste buds (ง)."""

PICTURE = {
    'seven': 'front',
    'nine': 'back',
    'bud': 'bud',
    'centre': 'cortex',
}
# part: its work
FACTS = {
    'bud': 'cells that meet the food',
    'front': 'seventh nerve, front of the tongue',
    'back': 'ninth nerve, back of the tongue',
    'cortex': 'where taste is felt',
}
WANTED = {
    'seven': lambda f: "seventh" in f,
    'nine': lambda f: "ninth" in f,
    'bud': lambda f: "food" in f,
    'centre': lambda f: "felt" in f,
}


def solve(case='seven', parts=('bud', 'front', 'back', 'cortex')):
    return parts.index(PICTURE[case]) + 1


def check(case='seven', parts=('bud', 'front', 'back', 'cortex')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'seven', "parts": ('bud', 'front', 'back', 'cortex')}
VARIANTS = [{"case": c, "parts": ('back', 'bud', 'cortex', 'front')} for c in PICTURE if c != 'seven']
ANSWER = solve(**PARAMS)
