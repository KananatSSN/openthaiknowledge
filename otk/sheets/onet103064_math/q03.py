"""ข้อ 3 — 4.71 + 3.4 = 8.11.

``check`` works with exact fractions; a is the 2.355."""
from fractions import Fraction

PARAMS = {'a': 2.355}
ANSWER = 8.11
TOL = 1e-09
VARIANTS = [{'a': 1.255}]


def solve(a=2.355):
    return round(2 * a + 3.4, 9)


def check(a=2.355):
    return float(Fraction(str(a)) / Fraction(1, 2) + 3 + Fraction(2, 5))

