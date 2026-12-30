"""ข้อ 18 — 1/12 + 11/12 = 1, so ก = 2.

``check`` uses the common denominator 60; n is the 11."""
from fractions import Fraction

PARAMS = {'n': 11}
ANSWER = 2
VARIANTS = [{'n': 23}]


def solve(n=11):
    return 2 * (Fraction(8, 15) - Fraction(9, 20) + Fraction(n, 12))


def check(n=11):
    return 2 * (8 * 4 - 9 * 3 + n * 5) // 60

