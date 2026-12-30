"""ข้อ 7 — 5 units are 25 pieces.

``check`` tries the value of a unit; d is the difference."""
from fractions import Fraction

PARAMS = {'d': 25}
ANSWER = 45
VARIANTS = [{'d': 30}]


def solve(d=25):
    return Fraction(d, 9 - 4) * 9


def check(d=25):
    return next(9 * u for u in range(1, 100) if 9 * u - 4 * u == d)

