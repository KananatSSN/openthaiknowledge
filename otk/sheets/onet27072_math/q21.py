"""ข้อ 21 — 0.9 ÷ 0.03 = 30.

``check`` uses exact fractions; a is the 0.5."""
from fractions import Fraction

PARAMS = {'a': 0.5}
ANSWER = 30
TOL = 1e-09
VARIANTS = [{'a': 0.25}]


def solve(a=0.5):
    return (3.6 - 2.7) / (0.06 * a)


def check(a=0.5):
    return float((3 + Fraction(3, 5) - 2 - Fraction(7, 10)) / (Fraction(6, 100) * Fraction(a)))

