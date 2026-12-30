"""ข้อ 1 — Steps of 4.

``check`` tries whole A; d is the point D."""
from fractions import Fraction

PARAMS = {'d': 25}
ANSWER = 13
VARIANTS = [{'d': 27}]


def solve(d=25):
    return 17 - Fraction(d - 17, 2)


def check(d=25):
    return next(a for a in range(-50, 17) if a + 3 * (17 - a) == d)

