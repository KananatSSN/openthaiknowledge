"""ข้อ 2 — 3.5 ÷ 0.7 = 5.

``check`` multiplies with the reciprocal; d is the 0.25."""
from fractions import Fraction

PARAMS = {'d': 0.25}
ANSWER = 5
TOL = 1e-09
VARIANTS = [{'d': 0.95}]


def solve(d=0.25):
    return round((3.25 + d) / 0.7, 9)


def check(d=0.25):
    return float((Fraction(13, 4) + Fraction(str(d))) * Fraction(10, 7))

