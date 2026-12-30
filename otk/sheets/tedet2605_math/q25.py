"""ข้อ 25 — 2/x = √3 − √2 and 2/y = √3 + √2: 12 + 8 = 20.

``check`` computes in floating point; p is the 3."""
from math import sqrt

PARAMS = {'p': 3}
ANSWER = 20
VARIANTS = [{'p': 7}]


def solve(p=3):
    return 4 * p + 8


def check(p=3):
    x, y = 2 / (sqrt(p) - sqrt(2)), 2 / (sqrt(p) + sqrt(2))
    return round((2 / x + 2 / y) ** 2 + (2 / x - 2 / y) ** 2, 9)

