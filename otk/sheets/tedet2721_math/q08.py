"""ข้อ 8 — 71.4 − 50.

``check`` works in half hours; d is the distance."""
from fractions import Fraction

PARAMS = {'d': 750}
ANSWER = 21
VARIANTS = [{'d': 630}]


def solve(d=750):
    return (Fraction(d * 2, 21) - Fraction(d, 15) + Fraction(1, 2)) // 1


def check(d=750):
    return round(2 * d / 21) - round(d / 15)

