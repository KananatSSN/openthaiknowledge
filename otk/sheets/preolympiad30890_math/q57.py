"""ข้อ 57 — "Not odd, or not heads" fails only for odd with heads: 1 − ½·½ = 3/4.

(Read as "neither odd nor heads" it would be 1/4, also an option.) A die with ``faces`` faces.
``check`` lists the outcomes."""
from fractions import Fraction
from itertools import product

PARAMS = {'faces': 6}
ANSWER = Fraction(3, 4)
VARIANTS = [{'faces': 5}, {'faces': 9}, {'faces': 7}]


def solve(faces=6):
    return 1 - Fraction((faces + 1) // 2, faces) / 2


def check(faces=6):
    outcomes = list(product(range(1, faces + 1), 'HT'))
    return Fraction(sum(d % 2 == 0 or c != 'H' for d, c in outcomes), len(outcomes))
