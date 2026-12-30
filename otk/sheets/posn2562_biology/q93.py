"""Q93: of the four, endorphin is the one made by the front of the pituitary (ค)."""

PICTURE = {
    'front': 'front',
    'back': 'back',
    'pineal': 'pineal',
    'thyroid': 'thyroid',
}
# gland: a messenger it sends out
FACTS = {
    'pineal': 'melatonin',
    'front': 'endorphin',
    'back': 'oxytocin',
    'thyroid': 'calcitonin',
}
WANTED = {
    'front': lambda f: f == "endorphin",
    'back': lambda f: f == "oxytocin",
    'pineal': lambda f: f == "melatonin",
    'thyroid': lambda f: f == "calcitonin",
}


def solve(case='front', parts=('pineal', 'front', 'back', 'thyroid')):
    return parts.index(PICTURE[case]) + 1


def check(case='front', parts=('pineal', 'front', 'back', 'thyroid')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Match organ X, the front pituitary, with its messenger."""
    options = {"ก": "melatonin", "ข": "calcitonin", "ค": "endorphin", "ง": "oxytocin"}
    return [mark for mark, name in options.items() if name == FACTS["front"]]


PARAMS = {"case": 'front', "parts": ('pineal', 'front', 'back', 'thyroid')}
VARIANTS = [{"case": c, "parts": ('back', 'pineal', 'thyroid', 'front')} for c in PICTURE if c != 'front']
ANSWER = solve(**PARAMS)
