"""ข้อ 3 — 1/(1 − 2/3).

``check`` evaluates the angle."""
from math import asin, cos, sqrt

PARAMS = {'n': 3}
ANSWER = 3
VARIANTS = [{'n': 4}, {'n': 5}]


def solve(n=3):
    return n / (n - 2)


def check(n=3):
    return 1 / cos(2 * asin(1 / sqrt(n)))
