"""ข้อ 14 — The radius is 1 and the circumference 6.28, so the other side is 2.14.

``check`` closes in on the radius by halving; a is the area."""
from math import sqrt

PARAMS = {'a': 3.14}
ANSWER = 2.14
TOL = 1e-09
VARIANTS = [{'a': 12.56}]


def solve(a=3.14):
    return 3.14 * sqrt(a / 3.14) - 1


def check(a=3.14):
    low, high = 0, 100
    for _ in range(80):
        r = (low + high) / 2
        low, high = (r, high) if 3.14 * r * r < a else (low, r)
    return (2 * 3.14 * low - 2) / 2 * 1

