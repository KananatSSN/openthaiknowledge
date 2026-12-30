"""ข้อ 9 — 12 : 8 = 3 : 2, so 3 + 4 = 7.

``check`` searches the smallest ratio; g is the number of girls."""
from fractions import Fraction

PARAMS = {'g': 8}
ANSWER = 7
VARIANTS = [{'g': 10}]


def solve(g=8):
    r = Fraction(12, g)
    return r.numerator + 2 * r.denominator


def check(g=8):
    return next(a + 2 * b for b in range(1, 50) for a in range(1, 50) if a * g == 12 * b)

