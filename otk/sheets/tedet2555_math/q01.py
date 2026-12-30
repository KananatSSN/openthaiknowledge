"""ข้อ 1 — 0.555… = 5/9.

``check`` compares decimals of small fractions; d is the digit 5."""
from fractions import Fraction

PARAMS = {'d': 5}
ANSWER = 14
VARIANTS = [{'d': 6}]


def solve(d=5):
    x = Fraction(d, 9)
    return x.numerator + x.denominator


def check(d=5):
    return next(a + b for b in range(1, 50) for a in range(1, b) if a * 10 ** 12 // b == int(str(d) * 12))

