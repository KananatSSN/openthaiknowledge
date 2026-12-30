"""ข้อ 7 — 1/3 − 1/8 = 5/24 and 2/3 − 5/24 = 11/24.

``check`` adds the three cards of the row; k is the 8."""
from fractions import Fraction

PARAMS = {'k': 8}
ANSWER = 35
VARIANTS = [{'k': 9}]


def solve(k=8):
    x = Fraction(2, 3) - (Fraction(1, 3) - Fraction(1, k))
    return x.numerator + x.denominator


def check(k=8):
    for b in range(2, 100):
        for a in range(1, b):
            middle = Fraction(2, 3) - Fraction(a, b)
            if Fraction(1, k) + middle == Fraction(1, 3):
                return a + b

