"""ข้อ 8 — −11 = 2 − a.

``check`` tries whole a; x is the root 6."""
from fractions import Fraction

PARAMS = {'x': 6}
ANSWER = 13
VARIANTS = [{'x': 9}]


def solve(x=6):
    return Fraction(x, 3) + 2 * x - 1


def check(x=6):
    return next(a for a in range(200) if -2 * x + 1 == Fraction(x, 3) - a)

