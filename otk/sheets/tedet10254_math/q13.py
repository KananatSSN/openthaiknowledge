"""ข้อ 13 — 10² to 31².

``check`` tests the numbers; d is the number of digits."""
from math import isqrt

PARAMS = {'d': 3}
ANSWER = 22
VARIANTS = [{'d': 2}]


def solve(d=3):
    return isqrt(10 ** d - 1) - isqrt(10 ** (d - 1) - 1)


def check(d=3):
    return sum(len(str(k * k)) == d for k in range(1, 10 ** d))

