"""Q13: short legs are dominant on the X; F1 of the second cross gives 3 short to 1 long (ง)."""

PICTURE = {
    'three': 'mixed_short',
    'half': 'mixed_long',
    'split': 'long_short',
    'all': 'short_long',
}
# couple: ((the mother's two X), the father's X); True is the short-leg allele
FACTS = {
    'mixed_short': ((True, False), True),
    'mixed_long': ((True, False), False),
    'long_short': ((False, False), True),
    'short_long': ((True, True), False),
}
WANTED = {
    'three': lambda f: legs(f) == (2, 1),
    'half': lambda f: legs(f) == (1, 1),
    'split': lambda f: legs(f) == (2, 0),
    'all': lambda f: legs(f) == (2, 2),
}


def solve(case='three', parts=('mixed_short', 'mixed_long', 'long_short', 'short_long')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='three', parts=('mixed_short', 'mixed_long', 'long_short', 'short_long')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def legs(couple):
    """Short-legged daughters and sons, each of two."""
    mother, father = couple
    return sum(x or father for x in mother), sum(mother)


def paper():
    """Find the allele's place from both crosses, then test the two predictions."""
    assert legs(((False, False), True)) == (2, 0) and legs(((True, True), False)) == (2, 2)
    first, second = legs(((True, False), False)), legs(((True, False), True))
    claims = {"ก": False, "ข": False, "ค": first[0] == 2, "ง": sum(second) == 3}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'three', "parts": ('mixed_short', 'mixed_long', 'long_short', 'short_long')}
VARIANTS = [{"case": c, "parts": ('long_short', 'mixed_short', 'short_long', 'mixed_long')} for c in PICTURE if c != 'three']
ANSWER = solve(**PARAMS)
