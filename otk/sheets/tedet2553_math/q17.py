"""ข้อ 17 — 10 + 23.

``check`` works out the brackets one after another; k is the 40."""
from fractions import Fraction

PARAMS = {'k': 40}
ANSWER = 33
VARIANTS = [{'k': 80}]


def solve(k=40):
    return 10 + Fraction(1, 2) * Fraction(23, 20) * k


def check(k=40):
    x = Fraction(3, 4) - Fraction(7, 2) * Fraction(-1, 4)
    x = Fraction(9, 5) + Fraction(-2, 5) * x
    return 10 - Fraction(1, 2) * x / Fraction(-1, k)

