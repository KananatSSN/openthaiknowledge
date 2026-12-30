"""ข้อ 100 — 1 − (3/4) sin² 2x = 1/4 needs sin² 2x = 1: x = π/4, 3π/4, 5π/4, sum 9π/4.

``check`` finds the points where the sum of powers touches its minimum; top is the end of the interval in units of π/2."""
from math import cos, pi, sin

PARAMS = {'top': 3}
ANSWER = 9 * 3.141592653589793 / 4
VARIANTS = [{'top': 4}]


def solve(top=3):
    return sum((2 * k + 1) * pi / 4 for k in range(top))


def check(top=3):
    n = 1200 * top
    xs = [top * pi / 2 * k / n for k in range(n + 1)]
    return sum(x for x in xs if abs(sin(x) ** 6 + cos(x) ** 6 - 1 / 4) < 1e-9)
