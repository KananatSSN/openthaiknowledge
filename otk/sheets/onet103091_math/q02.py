"""ข้อ 2 — 16 − 4 = 12.

``check`` searches the roots; a is the 256."""
from math import isqrt

PARAMS = {'a': 256}
ANSWER = 12
VARIANTS = [{'a': 196}]


def solve(a=256):
    return isqrt(a) - 4


def check(a=256):
    return next(r for r in range(100) if r * r == a) - next(r for r in range(100) if r ** 3 == 64)

