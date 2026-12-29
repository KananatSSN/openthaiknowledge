"""ข้อ 9 — The area 2√(48x)(9 − x) is greatest at x = 3: 24 · 6 = 144.

``check`` searches for the maximum."""
from math import sqrt

PARAMS = {'c': 9}
ANSWER = 144
VARIANTS = [{'c': 12}]


def solve(c=9):
    return 2 * sqrt(48 * c / 3) * (c - c / 3)


def check(c=9):
    def area(x):
        return 2 * sqrt(48 * x) * (c - x)
    lo, hi = 0.0, float(c)
    for _ in range(200):
        u, v = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (u, hi) if area(u) < area(v) else (lo, v)
    return area(lo)
