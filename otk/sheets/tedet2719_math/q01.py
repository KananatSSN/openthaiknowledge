"""ข้อ 1 — 45/12 + 34/12 − 19/12 = 60/12.

``check`` adds whole parts and twelfths apart; k is the numerator over 12."""
from fractions import Fraction

PARAMS = {'k': 7}
ANSWER = 5
VARIANTS = [{'k': 1}]


def solve(k=7):
    return 3 + Fraction(3, 4) + 2 + Fraction(5, 6) - 1 - Fraction(k, 12)


def check(k=7):
    whole, twelfths = 3 + 2 - 1, 9 + 10 - k
    return whole + Fraction(twelfths, 12)

