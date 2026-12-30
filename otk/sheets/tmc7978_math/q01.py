"""ข้อ 1 — 1/x · (1 + 1/3 + 1/4) = 19/(12x) = 1/60 gives x = 95.

``check`` tries the values of x; right is the 60."""
from fractions import Fraction

PARAMS = {'right': 60}
ANSWER = 95
VARIANTS = [{'right': 12}]


def solve(right=60):
    return Fraction(19, 12) * right


def check(right=60):
    return next(x for x in range(1, 1000) if Fraction(1, x) + Fraction(1, 3 * x) + Fraction(1, 4 * x) == Fraction(1, right))

