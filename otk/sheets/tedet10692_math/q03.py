"""ข้อ 3 — 3/2 − 3/2.

``check`` works with whole numbers over 52; k is the 6."""
from fractions import Fraction

PARAMS = {'k': 6}
ANSWER = 0
VARIANTS = [{'k': 2}]


def solve(k=6):
    return Fraction(-3, 26) * ((-2) ** 3 - 5) - k * Fraction(-1, 2) ** 2


def check(k=6):
    top = -6 * (-8 - 5) - k * 13                 # over 52
    return top // 52 if top % 52 == 0 else None

