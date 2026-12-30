"""ข้อ 11 — Moving the 60 cm blade gives height times chord: 60 · 60√2, so 3600 · 4/100 = 144.

``check`` adds thin strips; h is the 60."""
from math import pi, sin, sqrt

PARAMS = {'h': 60}
ANSWER = 144
TOL = 1e-09
VARIANTS = [{'h': 50}]


def solve(h=60):
    return h * h * 4 // 100


def check(h=60):
    n, area = 20000, 0.0
    for k in range(n):
        t = pi / 4 + pi / 2 * (k + 0.5) / n
        area += h * h * sin(t) * pi / 2 / n              # the blade is h high, the strip h*sin(t)*dt wide
    a = round(area / sqrt(2), 2)
    return a * 4 / 100

