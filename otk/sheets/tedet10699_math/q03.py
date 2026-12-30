"""ข้อ 3 — 360 = 2³ · 3² · 5.

``check`` tries the numbers; m is the 360."""
from math import isqrt

PARAMS = {'m': 360}
ANSWER = 10
VARIANTS = [{'m': 540}]


def solve(m=360):
    a, p = 1, 2
    while m > 1:
        odd = 0
        while m % p == 0:
            m //= p
            odd ^= 1
        a *= p if odd else 1
        p += 1
    return a


def check(m=360):
    return next(a for a in range(1, m + 1) if isqrt(a * m) ** 2 == a * m)

