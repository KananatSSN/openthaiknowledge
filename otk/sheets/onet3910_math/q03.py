"""ข้อ 3 — 10.5 ÷ 14/3 = 2.25, and 1.5 more are 3.75.

``check`` works with exact fractions; n is the 21."""
from fractions import Fraction

PARAMS = {'n': 21}
ANSWER = 3.75
TOL = 1e-09
VARIANTS = [{'n': 14}]


def solve(n=21):
    return 1.5 + n * 3 / 28


def check(n=21):
    return float(Fraction(3, 2) + Fraction(n, 2) / Fraction(14, 3))

