"""ข้อ 1 — √180 = 6√5.

``check`` squares the ratio; n is the 180."""
from math import isqrt, sqrt

PARAMS = {'n': 180}
ANSWER = 6
VARIANTS = [{'n': 245}]


def solve(n=180):
    return isqrt(n // 5)


def check(n=180):
    return next(k for k in range(1, 100) if abs(k * sqrt(5) - sqrt(n)) < 1e-9)

