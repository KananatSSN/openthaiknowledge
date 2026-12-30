"""ข้อ 1 — 9 · 10 · 14/(8 · 21 · 25) = 1260/4200 = 0.30.

``check`` multiplies exact fractions; n is the 14."""
from fractions import Fraction

PARAMS = {'n': 14}
ANSWER = 0.3
TOL = 1e-09
VARIANTS = [{'n': 7}]


def solve(n=14):
    return 90 * n / 4200


def check(n=14):
    return float(Fraction(9, 8) * Fraction(10, 21) * Fraction(n, 25))

