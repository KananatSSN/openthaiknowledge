"""ข้อ 8 — 25 · 18 = 450, and 25 + 18 = 43.

``check`` uses (a + b)² = (a − b)² + 4ab; p is the 450."""
from math import isqrt

PARAMS = {'p': 450}
ANSWER = 43
VARIANTS = [{'p': 260}]


def solve(p=450):
    return next(a + b for b in range(1, p) for a in (b + 7,) if a * b == p)


def check(p=450):
    return isqrt(49 + 4 * p)

