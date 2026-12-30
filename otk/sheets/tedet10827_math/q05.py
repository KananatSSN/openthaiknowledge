"""ข้อ 5 — 15% of 40.

``check`` counts the pupils; s is the 25% for the sea."""
from fractions import Fraction

PARAMS = {'s': 25}
ANSWER = 6
VARIANTS = [{'s': 20}]


def solve(s=25):
    return Fraction(40 * (100 - 30 - s - 20 - 10), 100)


def check(s=25):
    left = 40
    for p in (30, s, 20, 10):
        left -= 40 * p // 100
    return left

