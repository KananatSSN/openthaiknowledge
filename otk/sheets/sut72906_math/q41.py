"""ข้อ 41 — f_xy ของ xy ln(xy) = ln(xy) + 2; at (1, 1): 2. ``check``: mixed central difference."""

import math

PARAMS = {"x0": 1.0, "y0": 1.0}
ANSWER = 2.0
VARIANTS = [{"x0": 2.0}, {"y0": 3.0}, {"x0": 0.5, "y0": 0.7}]
TOL = 1e-6


def solve(x0=1.0, y0=1.0):
    return math.log(x0 * y0) + 2


def check(x0=1.0, y0=1.0):
    def f(x, y):
        return x * y * math.log(x * y)

    h = 1e-4
    return (f(x0 + h, y0 + h) - f(x0 + h, y0 - h) - f(x0 - h, y0 + h) + f(x0 - h, y0 - h)) / (4 * h * h)
