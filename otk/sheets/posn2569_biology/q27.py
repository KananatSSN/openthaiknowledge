"""Q27: a round red plant crossed with a long yellow one gives round red and long red, 1 : 1. It is AaBB (ข)."""

from collections import Counter
from itertools import product

#: Eight offspring of the test cross with aabb.
FRUITS = {
    "all_alike": {("round", "red"): 8},
    "two_shapes": {("round", "red"): 4, ("long", "red"): 4},
    "two_colours": {("round", "red"): 4, ("round", "yellow"): 4},
    "four_kinds": {("round", "red"): 2, ("round", "yellow"): 2, ("long", "red"): 2, ("long", "yellow"): 2},
}
PICTURE = {"AABB": "all_alike", "AaBB": "two_shapes", "AABb": "two_colours", "AaBb": "four_kinds"}


def solve(case='AaBB', parts=('all_alike', 'two_shapes', 'two_colours', 'four_kinds')):
    return "ABCD"[parts.index(PICTURE[case])]


def offspring(genotype):
    """Eight offspring with aabb, from the gametes."""
    gametes = [a + b for a, b in product(genotype[:2], genotype[2:])]
    kinds = Counter(("round" if g[0] == "A" else "long", "red" if g[1] == "B" else "yellow") for g in gametes)
    return {kind: 2 * n for kind, n in kinds.items()}


def check(case="AaBB", parts=('all_alike', 'two_shapes', 'two_colours', 'four_kinds')):
    found = [mark for mark, part in zip("ABCD", parts) if FRUITS[part] == offspring(case)]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'AaBB', "parts": ('all_alike', 'two_shapes', 'two_colours', 'four_kinds')}
VARIANTS = [{"case": c, "parts": ('two_colours', 'all_alike', 'four_kinds', 'two_shapes')} for c in PICTURE if c != 'AaBB']
ANSWER = solve(**PARAMS)
