"""ข้อ 11 — 2,250 = 2 · 3² · 5³.

``check`` tries 1, 2, 3, …; n is the 2,250."""
from math import isqrt

PARAMS = {'n': 2250}
ANSWER = 10
VARIANTS = [{'n': 1350}]


def solve(n=2250):
    a = n
    for p in range(2, 100):
        while a % (p * p) == 0:
            a //= p * p
    return a


def check(n=2250):
    return next(a for a in range(1, n + 1) if isqrt(n * a) ** 2 == n * a)

