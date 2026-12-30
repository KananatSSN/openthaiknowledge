"""ข้อ 15 — The first equality is x = π − πx/180, so x = 180π/(180 + π).

``check`` steps along to the first sign change; d is the number of degrees in π."""
from math import pi, sin

PARAMS = {'d': 180}
ANSWER = 180 * pi / (180 + pi)
VARIANTS = [{'d': 90}]


def solve(d=180):
    return d * pi / (d + pi)


def check(d=180):
    def g(x):
        return sin(x) - sin(pi * x / d)
    a = 0.01
    while g(a) * g(a + 0.01) > 0:
        a += 0.01
    b = a + 0.01
    for _ in range(100):
        x = (a + b) / 2
        a, b = (x, b) if g(x) * g(a) > 0 else (a, x)
    return a
