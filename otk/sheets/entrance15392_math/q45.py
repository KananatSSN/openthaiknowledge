"""ข้อ 45 — Centre (2, 1), radius 5, and the point is 10 from the centre: 15 + 5.

``check`` measures to points round the circle."""
from math import cos, hypot, pi, sin

PARAMS = {'px': 10}
ANSWER = 20
VARIANTS = [{'px': 8}]
TOL = 1e-6


def solve(px=10):
    return 2 * hypot(px - 2, 6)


def check(px=10):
    d = [hypot(2 + 5 * cos(t) - px, 1 + 5 * sin(t) - 7) for t in (k * pi / 10000 for k in range(20000))]
    return max(d) + min(d)
