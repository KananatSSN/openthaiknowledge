"""ข้อ 7 — n = 2k²: 2, 8 and 18.

``check`` tests every n; m is the upper bound 20."""
from math import isqrt

PARAMS = {'m': 20}
ANSWER = 3
VARIANTS = [{'m': 60}]


def solve(m=20):
    return isqrt((m - 1) // 2)


def check(m=20):
    squares = {k * k for k in range(100)}
    return sum(2 * n in squares for n in range(2, m))

