"""ข้อ 9 — The comet is 30 further out than (p, 0) and x + p = 60, so p = 15, the distance from (−p, 0) to the vertex.

``check`` bisects for p and walks along the parabola."""
from math import hypot, sqrt

PARAMS = {'near': False}                        # the comet is on the side of the vertex
ANSWER = 15
VARIANTS = [{'near': True}]


def solve(near=False):
    return (60 + 30 if near else 60 - 30) / 2


def check(near=False):
    d, h = (-30 if near else 30), 30 * sqrt(3)
    lo, hi = 30.0 if near else 0.001, 200.0
    for _ in range(100):
        p = (lo + hi) / 2
        lo, hi = (p, hi) if 4 * p * (p + d) < h * h else (lo, p)
    return min(hypot(y * y / (4 * lo) + lo, y) for y in (k / 10 for k in range(-1000, 1001)))
