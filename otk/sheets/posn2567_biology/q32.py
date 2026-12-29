"""Q32: Parkinson's disease follows the loss of dopamine-making cells in the midbrain (ข)."""

PICTURE = {
    'tremor': 'substantia_nigra',
    'mood': 'raphe',
    'night': 'pineal',
    'relief': 'pituitary',
}
# place: main messenger made there
FACTS = {
    'substantia_nigra': 'dopamine',
    'raphe': 'serotonin',
    'pineal': 'melatonin',
    'pituitary': 'endorphin',
}
WANTED = {
    'tremor': lambda f: f == "dopamine",
    'mood': lambda f: f == "serotonin",
    'night': lambda f: f == "melatonin",
    'relief': lambda f: f == "endorphin",
}


def solve(case='tremor', parts=('substantia_nigra', 'raphe', 'pineal', 'pituitary')):
    return parts.index(PICTURE[case]) + 1


def check(case='tremor', parts=('substantia_nigra', 'raphe', 'pineal', 'pituitary')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'tremor', "parts": ('substantia_nigra', 'raphe', 'pineal', 'pituitary')}
VARIANTS = [{"case": c, "parts": ('pineal', 'substantia_nigra', 'pituitary', 'raphe')} for c in PICTURE if c != 'tremor']
ANSWER = solve(**PARAMS)
