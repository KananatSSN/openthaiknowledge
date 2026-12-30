"""ข้อ 10 — 14/5 · 20/7.

``check`` adds the parts; k is the 4 fifths."""
from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = 8
VARIANTS = [{'k': 1}]


def solve(k=4):
    return (2 + Fraction(k, 5)) * (2 + Fraction(6, 7))


def check(k=4):
    return Fraction((10 + k) * (14 + 6), 5 * 7)

