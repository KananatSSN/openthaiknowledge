"""ข้อ 24 — The disc of area 4π without the square with diagonal 4, whose area is 8.

``check`` adds thin strips; r is the radius."""
from math import pi, sqrt

PARAMS = {'r': 2}
ANSWER = 4 * 3.141592653589793 - 8
VARIANTS = [{'r': 3}]
TOL = 1e-4


def solve(r=2):
    # the square |x| + |y| < 2 lies inside the disc
    return pi * r * r - 8


def check(r=2):
    n = 200000
    total = 0.0
    for k in range(n):
        x = (k + 0.5) * r / n
        total += sqrt(r * r - x * x) - max(0.0, 2 - x)
    return 4 * total * r / n
