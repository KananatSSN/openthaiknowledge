"""ข้อ 17 — 48.75 and 59.25 kg.

``check`` works in grams; m is the difference in tenths of a kilogram."""
from fractions import Fraction

PARAMS = {'m': 105}
ANSWER = 108
VARIANTS = [{'m': 125}]


def solve(m=105):
    e = Fraction(135, 2) * Fraction(13, 18)
    return 2 * e + Fraction(m, 10)


def check(m=105):
    english = 67500 // 18 * 13
    maths = english + 100 * m
    return (english + maths) / 1000

