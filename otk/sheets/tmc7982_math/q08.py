"""ข้อ 8 — The terms are the signs of sin and cos: −20 + 6π ≈ −1.15 is in the fourth quadrant, so −1 + 1 = 0.

``check`` evaluates the formula; x is the number."""
from math import cos, pi, sin, sqrt

PARAMS = {'x': -20}
ANSWER = 0
VARIANTS = [{'x': 20}]


def solve(x=-20):
    return (2, 0, -2, 0)[int((x % (2 * pi)) // (pi / 2))]


def check(x=-20):
    return round(sin(x) / sqrt(1 - cos(x) ** 2) + cos(x) / sqrt(1 - sin(x) ** 2), 9)
