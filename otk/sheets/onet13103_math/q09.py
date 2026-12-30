"""ข้อ 9 — The rectangle is 24 by 14: 336 + 154 = 490.

``check`` takes the corners away from the whole box; n is the 38."""
from fractions import Fraction

PARAMS = {'n': 38}
ANSWER = 490
VARIANTS = [{'n': 35}]


def solve(n=38):
    return (n - 14) * 14 + 154


def check(n=38):
    corner = Fraction(7 * 7) - Fraction(22, 7) * 49 / 4
    return n * 14 - 4 * corner

