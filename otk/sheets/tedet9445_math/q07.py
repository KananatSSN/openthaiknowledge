"""ข้อ 7 — 14 · 18 − 150.

``check`` adds the strips; p is the 20 percent."""
from fractions import Fraction

PARAMS = {'p': 20}
ANSWER = 102
VARIANTS = [{'p': 40}]


def solve(p=20):
    return 14 * Fraction(15 * (100 + p), 100) - 150


def check(p=20):
    side, long = 10 * 2 / 5, 15 * p / 100
    return round(side * 15 + 10 * long + side * long, 9)

