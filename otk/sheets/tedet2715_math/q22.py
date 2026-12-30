"""ข้อ 22 — 294 3/7 − 213 2/7 = 81 1/7.

``check`` subtracts what evaporated; k is the 3 of 3/7."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 89
VARIANTS = [{'k': 4}]


def solve(k=3):
    x = Fraction(294 * 7 + k, 7) - Fraction(213 * 7 + 2, 7)
    return x.numerator // x.denominator + x.numerator % x.denominator + x.denominator


def check(k=3):
    start = 298 + Fraction(3, 4)
    gone = (start - 213 - Fraction(2, 7)) - (start - 294 - Fraction(k, 7))
    whole = int(gone)
    rest = gone - whole
    return whole + rest.numerator + rest.denominator

