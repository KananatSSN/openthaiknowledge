"""Q30: a crab, like other arthropods, has its nerve cord along the belly (ง)."""

PICTURE = {
    'belly': 'crab',
    'back': 'fish',
    'ring': 'star',
    'one': 'squirt',
}
# animal: its nervous system
FACTS = {
    'crab': 'cord along the belly',
    'fish': 'cord along the back',
    'star': 'ring with a cord in each arm',
    'squirt': 'one ganglion, no long cord',
}
WANTED = {
    'belly': lambda f: "belly" in f,
    'back': lambda f: "back" in f,
    'ring': lambda f: "ring" in f,
    'one': lambda f: "one ganglion" in f,
}


def solve(case='belly', parts=('crab', 'fish', 'star', 'squirt')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='belly', parts=('crab', 'fish', 'star', 'squirt')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'belly', "parts": ('crab', 'fish', 'star', 'squirt')}
VARIANTS = [{"case": c, "parts": ('star', 'crab', 'squirt', 'fish')} for c in PICTURE if c != 'belly']
ANSWER = solve(**PARAMS)
