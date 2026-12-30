"""ข้อ 8 — 945 = 3³ · 5 · 7.

``check`` tries 1, 2, 3, …; n is the 945."""
from math import isqrt

PARAMS = {'n': 945}
ANSWER = 105
VARIANTS = [{'n': 540}]


def solve(n=945):
    a = 1
    for p in range(2, n + 1):
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        a *= p ** (k % 2)
    return a


def check(n=945):
    return next(a for a in range(1, n + 1) if isqrt(n * a) ** 2 == n * a)

