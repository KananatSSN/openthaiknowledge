"""ข้อ 9 — 391 = 20² − 3² = 17 · 23.

``check`` divides by the small numbers; n is the 391."""
from math import isqrt

PARAMS = {'n': 391}
ANSWER = 40
VARIANTS = [{'n': 1147}]


def solve(n=391):
    a = isqrt(n) + 1
    while isqrt(a * a - n) ** 2 != a * a - n:
        a += 1
    return 2 * a


def check(n=391):
    p = next(p for p in range(2, n) if n % p == 0)
    return p + n // p

