"""Q30: Cy (curly) is dominant and CyCy dies as a larva. Curly x curly gives adults 2 curly : 1 straight (ข)."""

from fractions import Fraction
from itertools import product

#: Twelve adult flies: (curly, straight).
FLIES = {"two_to_one": (8, 4), "three_to_one": (9, 3), "one_to_one": (6, 6), "all_straight": (0, 12)}
#: Case: (one parent, the other, does CyCy die?), with C for Cy and + for the normal allele.
CROSSES = {"curly x curly": ("C+", "C+", True), "if CyCy lived": ("C+", "C+", False),
           "curly x straight": ("C+", "++", True), "straight x straight": ("++", "++", True)}
PICTURE = {"curly x curly": "two_to_one", "if CyCy lived": "three_to_one", "curly x straight": "one_to_one",
           "straight x straight": "all_straight"}


def solve(case='curly x curly', parts=('two_to_one', 'three_to_one', 'one_to_one', 'all_straight')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case="curly x curly", parts=('two_to_one', 'three_to_one', 'one_to_one', 'all_straight')):
    one, two, lethal = CROSSES[case]
    adults = [a + b for a, b in product(one, two) if not (lethal and a + b == "CC")]
    share = Fraction(sum("C" in fly for fly in adults), len(adults))
    found = [mark for mark, part in zip("ABCD", parts) if Fraction(FLIES[part][0], sum(FLIES[part])) == share]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'curly x curly', "parts": ('two_to_one', 'three_to_one', 'one_to_one', 'all_straight')}
VARIANTS = [{"case": c, "parts": ('one_to_one', 'two_to_one', 'all_straight', 'three_to_one')} for c in PICTURE if c != 'curly x curly']
ANSWER = solve(**PARAMS)
