"""ข้อ 39 — The area is 4∫₀³ x√(9 − x²) dx = 4 · 9 = 36.

``check`` integrates with x = 3 sin t."""
from math import cos, pi, sin, sqrt

PARAMS = {'c': 9}
ANSWER = 36
VARIANTS = [{'c': 4}]
TOL = 1e-4


def solve(c=9):
    return 4 * c ** 1.5 / 3


def check(c=9):
    n, r, total = 20000, sqrt(c), 0
    for i in range(n):
        t = pi / 2 * (i + 0.5) / n
        x = r * sin(t)
        total += 2 * sqrt(max(0, c * x * x - x ** 4)) * r * cos(t)
    return 2 * total * pi / 2 / n
