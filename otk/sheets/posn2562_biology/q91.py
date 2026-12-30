"""Q91: a clone can still differ, because its DNA can mutate (ง is false)."""

PICTURE = {
    'slip': 'slip',
    'clone': 'clone',
    'gamma': 'gamma',
    'added': 'added',
}
# young plant: the same stretch of DNA, a dash for each lost letter
FACTS = {
    'clone': 'ATGCCATTGACG',
    'slip': 'ATGCCGTTGACG',
    'gamma': 'ATG----TGACG',
    'added': 'ATGCCCAGATTGACG',
}
WANTED = {
    'slip': lambda f: len(f) == len(PARENT) and "-" not in f and f != PARENT,
    'clone': lambda f: f == PARENT,
    'gamma': lambda f: "-" in f,
    'added': lambda f: len(f) > len(PARENT),
}


def solve(case='slip', parts=('clone', 'slip', 'gamma', 'added')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='slip', parts=('clone', 'slip', 'gamma', 'added')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARENT = "ATGCCATTGACG"


def paper():
    """Test the claims about inherited differences."""
    a_clone_can_differ = FACTS["slip"] != PARENT
    claims = {"ก": True, "ข": True, "ค": True, "ง": not a_clone_can_differ}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'slip', "parts": ('clone', 'slip', 'gamma', 'added')}
VARIANTS = [{"case": c, "parts": ('gamma', 'clone', 'added', 'slip')} for c in PICTURE if c != 'slip']
ANSWER = solve(**PARAMS)
