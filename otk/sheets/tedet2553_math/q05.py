"""ข้อ 5 — 75 = 3 · 5².

``check`` tries a = 1, 2, 3, …; n is the 75."""
from math import isqrt

PARAMS = {'n': 75}
ANSWER = 3
VARIANTS = [{'n': 90}]


def solve(n=75):
    a, p, m = 1, 2, n
    while m > 1:
        k = 0
        while m % p == 0:
            m //= p
            k += 1
        a *= p if k % 2 else 1
        p += 1
    return a


def check(n=75):
    return next(a for a in range(1, n + 1) if isqrt(n * a) ** 2 == n * a)

