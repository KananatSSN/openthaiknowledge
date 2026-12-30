"""ข้อ 29 — With x²/3 + y²/2 ≤ 1 the largest (2x + y)² is 4 · 3 + 2 = 14 (11 when the major axis is on the Y axis).

``check`` walks round both ellipses; b2 is the squared half minor axis 2."""
from math import cos, pi, sin, sqrt

PARAMS = {'b2': 2}
ANSWER = 14
VARIANTS = [{'b2': 1}]
TOL = 1e-6


def solve(b2=2):
    return max(4 * 3 + b2, 4 * b2 + 3)


def check(b2=2):
    a, b, n = sqrt(3), sqrt(b2), 40000
    best = 0.0
    for k in range(n):
        t = 2 * pi * k / n
        best = max(best, (2 * a * cos(t) + b * sin(t)) ** 2, (2 * b * cos(t) + a * sin(t)) ** 2)
    return best
