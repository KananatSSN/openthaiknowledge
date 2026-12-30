"""ข้อ 11 — x² + 2ax + 2b is a square for a² = 2b: a = 10 and b = 50.

``check`` tests all pairs; m is the 50."""
from math import isqrt

PARAMS = {'m': 50}
ANSWER = 60
VARIANTS = [{'m': 40}]


def solve(m=50):
    k = isqrt(m // 2)
    return 2 * k + 2 * k * k


def check(m=50):
    return max(a + b for a in range(1, m + 1) for b in range(1, m + 1) if (7 * a - 5 * a) ** 2 == 4 * (3 * b - b))

