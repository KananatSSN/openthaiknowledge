"""ข้อ 19 — 105 and 120.

``check`` writes the lower row; s is the number above."""
from math import isqrt

PARAMS = {'s': 225}
ANSWER = 120
VARIANTS = [{'s': 196}]


def solve(s=225):
    n = isqrt(s)
    return n * (n + 1) // 2


def check(s=225):
    a, b, step = 0, 1, 1
    while a + b != s:
        step += 1
        a, b = b, b + step
    return b

