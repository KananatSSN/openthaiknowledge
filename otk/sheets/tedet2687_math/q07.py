"""ข้อ 7 — 5 6/9 is less than 5 7/9.

``check`` compares ninths; k is the 4 of the second fraction."""
from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = 7
VARIANTS = [{'k': 5}]


def solve(k=4):
    return 2 + k + 1


def check(k=4):
    return next(d for d in range(1, 50) if Fraction(29, 9) + 2 + Fraction(k, 9) < 5 + Fraction(d, 9))

