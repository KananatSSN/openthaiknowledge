"""ข้อ 23 — The time is 100/125 = 80 percent.

``check`` drives a way of 100 km; p is the 25 percent."""
from fractions import Fraction

PARAMS = {'p': 25}
ANSWER = 20
VARIANTS = [{'p': 60}]


def solve(p=25):
    return 100 - Fraction(10000, 100 + p)


def check(p=25):
    a = 100 / 50
    b = 100 / (50 * (1 + p / 100))
    return round(100 * (a - b) / a, 9)

