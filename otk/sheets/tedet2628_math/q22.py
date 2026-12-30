"""ข้อ 22 — 12 · 4 with the difference 8.

``check`` tries the ages; p is the 48."""
from math import isqrt

PARAMS = {'p': 48}
ANSWER = 12
VARIANTS = [{'p': 65}]


def solve(p=48):
    y = isqrt(p + 16) - 4
    return y + 8


def check(p=48):
    return next(b for b in range(5, 200) if b * (b - 8) == p)

