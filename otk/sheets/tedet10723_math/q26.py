"""ข้อ 26 — With s = 20 − t from C: 100 + (10 − s)² = 2s², so t = 30 − 10√3.

``check`` finds the time by bisection; c is the 10."""
from math import dist, sqrt

PARAMS = {'c': 10}
ANSWER = 40
VARIANTS = [{'c': 6}]


def solve(c=10):
    return 3 * c + c


def check(c=10):
    lo, hi = float(c), 2.0 * c
    for _ in range(200):
        t = (lo + hi) / 2
        P, R = (t - c, 0.0), (c, 2 * c - t)          # A = (0, c), B = (0, 0), the second point is on DC
        lo, hi = (t, hi) if dist(P, R) > dist((0, c), P) else (lo, t)
    assert abs(dist((0, c), R) - dist(P, R)) < 1e-6
    return next(a - b for a in range(100) for b in range(-50, 0) if abs(a + b * sqrt(3) - t) < 1e-9)

