"""ข้อ 10 — the distance is (x² − x + 2)/√2, least at x = 1/2.

``check`` narrows down on the nearest point."""
from math import sqrt

PARAMS = {'c': 2}
ANSWER = 1.237436867076458
VARIANTS = [{'c': 1}, {'c': 4}]


def solve(c=2):
    return (c - 1 / 4) / sqrt(2)


def check(c=2):
    def far(x):                                 # the foot of the perpendicular from (x, x²) to x − y = c
        t = (x - x * x - c) / 2
        return sqrt(t * t + t * t)
    lo, hi = -10.0, 10.0
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if far(a) < far(b) else (a, hi)
    return far(lo)
