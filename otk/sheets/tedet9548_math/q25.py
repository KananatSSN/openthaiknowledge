"""ข้อ 25 — 22 · 9 and 22 · 4.

``check`` uses the product of the numbers; s is their sum."""
from math import gcd, isqrt

PARAMS = {'s': 286}
ANSWER = 110
VARIANTS = [{'s': 814}]


def solve(s=286):
    return next(b - a for a in range(1, s) for b in [s - a] if a < b and gcd(a, b) == 22 and a * b // 22 == 792)


def check(s=286):
    # (a − b)² = (a + b)² − 4ab
    return isqrt(s * s - 4 * 22 * 792)

