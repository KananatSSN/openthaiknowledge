"""ข้อ 19 — She stands h from the building, then √(h² + 100²) = √3·h: h = 50√2.

``check`` bisects on the second angle."""
from math import atan2, hypot, pi, sqrt

PARAMS = {'d': 100}
ANSWER = 50 * sqrt(2)
VARIANTS = [{'d': 60}]


def solve(d=100):
    return d / sqrt(2)


def check(d=100):
    lo, hi = 0.0, 10.0 * d
    for _ in range(100):
        h = (lo + hi) / 2
        lo, hi = (h, hi) if atan2(h, hypot(h, d)) < pi / 6 else (lo, h)
    return lo
