"""ข้อ 23 — With t = tan x and s = 1 + t²: s² − 3ts + 2t² = 0; s = t is impossible, so s = 2t and x = π/4.

``check`` finds where the left side touches 0."""
from math import cos, pi, sin, sqrt, tan

PARAMS = {'d': 3}                               # tan(π/d + x)
ANSWER = (sqrt(3) + 1) / (1 - sqrt(3))
VARIANTS = [{'d': 6}]
TOL = 1e-6


def solve(d=3):
    u = tan(pi / d)
    return (u + 1) / (1 - u)


def check(d=3):
    def g(x):
        return abs(4 * sin(x) ** 2 - 6 * tan(x) + 2 / cos(x) ** 2)
    x = min((k * pi / 1001 for k in range(1, 500)), key=g)
    a, b = x - 0.004, x + 0.004
    for _ in range(80):
        p, q = a + (b - a) / 3, b - (b - a) / 3
        a, b = (a, q) if g(p) < g(q) else (p, b)
    return tan(pi / d + a) if g(a) < 1e-9 else None
