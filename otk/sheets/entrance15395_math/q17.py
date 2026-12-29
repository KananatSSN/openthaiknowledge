"""ข้อ 17 — A quarter of the circle is π; the rectangle is 1 × √3.

``check`` adds thin strips of the quarter outside the rectangle."""
from math import asin, cos, pi, sin, sqrt

PARAMS = {'deg': 60}
ANSWER = pi - sqrt(3)
VARIANTS = [{'deg': 45}]
TOL = 1e-5


def solve(deg=60):
    return pi - 4 * sin(deg * pi / 180) * cos(deg * pi / 180)


def check(deg=60):
    w, h = 2 * cos(deg * pi / 180), 2 * sin(deg * pi / 180)
    n, s, edge = 2000, 0, asin(w / 2)
    for lo, hi, cut in ((0, edge, h), (edge, pi / 2, 0)):
        d = (hi - lo) / n                       # x = 2 sin u, so dx = 2 cos u du
        s += sum((2 * cos(u) - cut) * 2 * cos(u) for u in (lo + (k + 0.5) * d for k in range(n))) * d
    return s
