"""ข้อ 23 — Two squares and four rectangles.

``check`` tries the length; s is the area of the net."""
from fractions import Fraction

PARAMS = {'s': 250}
ANSWER = 10
VARIANTS = [{'s': 210}]


def solve(s=250):
    return Fraction(s - 2 * 25, 4 * 5)


def check(s=250):
    return next(a for a in range(1, 100) if 2 * (5 * 5 + 5 * a + 5 * a) == s)

