"""ข้อ 18 — A mango is 350 g.

``check`` tries the weight; a is the box with six mangos."""
from fractions import Fraction

PARAMS = {'a': 2230}
ANSWER = 130
VARIANTS = [{'a': 2210}]


def solve(a=2230):
    m = Fraction(a - 1530, 2)
    return a - 6 * m


def check(a=2230):
    good = [1530 - 4 * m for m in range(1, 383) if 1530 - 4 * m + 6 * m == a]
    return good[0] if len(good) == 1 else None

