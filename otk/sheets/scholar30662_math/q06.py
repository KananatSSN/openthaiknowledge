"""ข้อ 6 — Outside |x| < 1 the curve is symmetric about the origin; the tent of area 1 on [−1, 1] moves area across: 2 : 4 = 1/2.

The ellipse has area 6. ``check`` integrates the part below the curve; k multiplies the right side of its equation."""
from math import cos, pi, sin, sqrt

PARAMS = {'k': 1}
ANSWER = 0.5
VARIANTS = [{'k': 2}]
TOL = 1e-4


def solve(k=1):
    return (3 * k - 1) / (3 * k + 1)


def check(k=1):
    a, b, n, below = 3 * sqrt(k / pi), 2 * sqrt(k / pi), 40000, 0
    for i in range(n):
        t = pi * (i + 0.5) / n - pi / 2
        x, h = a * sin(t), b * cos(t)
        y = (abs(x) - 1) * (1 if x > 1 else -1)
        below += (min(max(y, -h), h) + h) * a * cos(t)
    below *= pi / n
    parts = sorted((below, 6 * k - below))
    return parts[0] / parts[1]
