"""ข้อ 19 — S = 81(x + 60), so x + 60 must be a square: 64 and x = 4.

``check`` adds the terms; last is the 100."""
from math import isqrt

PARAMS = {'last': 100}
ANSWER = 4
VARIANTS = [{'last': 68}]


def solve(last=100):
    n, twice = last - 19, last + 20
    return next(x for x in range(1, 10 ** 4) if isqrt(n * (2 * x + twice) // 2) ** 2 * 2 == n * (2 * x + twice))


def check(last=100):
    x = 1
    while True:
        s = sum(x + k for k in range(20, last + 1))
        if round(s ** 0.5) ** 2 == s:
            return x
        x += 1
