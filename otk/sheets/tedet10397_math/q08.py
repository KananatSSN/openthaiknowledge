"""ข้อ 8 — The father is 40.

``check`` tries the age; g is the age of the grandfather."""
from fractions import Fraction

PARAMS = {'g': 76}
ANSWER = 10
VARIANTS = [{'g': 84}]


def solve(g=76):
    return Fraction(g + 4, 2 * 4)


def check(g=76):
    return next(x for x in range(1, 99) if 2 * (4 * x) - 4 == g)

