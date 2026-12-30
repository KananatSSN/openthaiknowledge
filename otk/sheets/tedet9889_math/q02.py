"""ข้อ 2 — 4, 5, 6 and 7.

``check`` tests the squares; b is the 50."""
from math import isqrt

PARAMS = {'b': 50}
ANSWER = 4
VARIANTS = [{'b': 90}]


def solve(b=50):
    return isqrt(b - 1) - isqrt(10)


def check(b=50):
    return sum(10 < x * x < b for x in range(1, b))

