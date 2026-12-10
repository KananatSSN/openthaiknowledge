"""ข้อ 18 — 0.375 = 375/1000 = 3/8: the denominator is 8.

The answer is the denominator. ``check`` searches the least denominator."""

from fractions import Fraction

PARAMS = {'thousandths': 375}
ANSWER = 8
VARIANTS = [{'thousandths': 125}, {'thousandths': 600}, {'thousandths': 444}]


def solve(thousandths=375):
    return Fraction(thousandths, 1000).denominator


def check(thousandths=375):
    return next(q for q in range(1, 1001) if thousandths * q % 1000 == 0)
