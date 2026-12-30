"""ข้อ 14 — 0.6 · 35 + 0.4 · 15.

``check`` counts in a school of 10,000; b is the 35%."""
from fractions import Fraction

PARAMS = {'b': 35}
ANSWER = 27
VARIANTS = [{'b': 45}]


def solve(b=35):
    return Fraction(60 * b + 40 * 15, 100)


def check(b=35):
    boys, girls = 6000, 4000
    like = boys // 100 * b + girls // 100 * 15
    return Fraction(like, 100)

