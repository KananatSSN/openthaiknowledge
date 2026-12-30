"""ข้อ 27 — The crescent has the area of the triangle ABC: 100.

``check`` integrates in thin strips; d is the diameter."""
from math import cos, pi, sin, sqrt

PARAMS = {'d': 20}
ANSWER = 100
TOL = 1e-09
VARIANTS = [{'d': 12}]


def solve(d=20):
    return d * d / 4


def check(d=20):
    r, n = d / 2, 20000
    s = 0.0
    for k in range(n):
        x = r * sin(pi * ((k + 0.5) / n - 0.5))
        w = r * cos(pi * ((k + 0.5) / n - 0.5)) * pi / n
        s += (sqrt(r * r - x * x) - (sqrt(2 * r * r - x * x) - r)) * w
    return round(s, 4)

