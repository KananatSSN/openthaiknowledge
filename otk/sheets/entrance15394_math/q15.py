"""ข้อ 15 — The distances are 10 ± 5, so c² = 15² − 5² = 200.

``check`` measures to points round the circle."""
from math import cos, hypot, pi, sin, sqrt

PARAMS = {'px': 10}
ANSWER = 10 * sqrt(2)
VARIANTS = [{'px': 8}]
TOL = 1e-6


def solve(px=10):
    return 2 * sqrt(5 * hypot(px - 2, 6))


def check(px=10):
    d = [hypot(2 + 5 * cos(t) - px, 1 + 5 * sin(t) - 7) for t in (k * pi / 10000 for k in range(20000))]
    return sqrt(max(d) ** 2 - min(d) ** 2)
