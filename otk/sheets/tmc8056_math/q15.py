"""ข้อ 15 — (a − b)²/(a + b)² = 4ab/8ab = 1/2, so the value is √2/2.

``check`` solves for a with b = 1; m is the 6."""
from math import sqrt

PARAMS = {'m': 6}
ANSWER = 2 ** 0.5 / 2
VARIANTS = [{'m': 3}]


def solve(m=6):
    return sqrt((m - 2) / (m + 2))


def check(m=6):
    lo, hi = 1.0, 100.0
    lo = m / 2
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if a * a + 1 < m * a else (lo, a)
    return (lo - 1) / (lo + 1)
