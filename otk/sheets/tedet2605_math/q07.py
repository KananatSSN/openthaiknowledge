"""ข้อ 7 — (x + 3)² − 2 = 7 − 2 = 5.

``check`` computes in floating point; p is the 7 below the root."""
from math import sqrt

PARAMS = {'p': 7}
ANSWER = 5
VARIANTS = [{'p': 11}]


def solve(p=7):
    return p - 2


def check(p=7):
    x = -3 + sqrt(p)
    return round(x * x + 6 * x + 7, 9)

