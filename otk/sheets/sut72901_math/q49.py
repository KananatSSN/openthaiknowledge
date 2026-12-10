"""ข้อ 49 — f_xy ของ cos²x + 2 cos x sin y + sin²y = −2 sin x cos y; at (π/3, π/6): −3/2. ``check``: mixed central difference."""

import math

PARAMS = {"x0": math.pi / 3, "y0": math.pi / 6}
ANSWER = -1.5
VARIANTS = [{"x0": 0.4}, {"y0": 1.0}, {"x0": 2.0, "y0": -0.5}]
TOL = 1e-6


def solve(x0=math.pi / 3, y0=math.pi / 6):
    return -2 * math.sin(x0) * math.cos(y0)


def check(x0=math.pi / 3, y0=math.pi / 6):
    def f(x, y):
        return math.cos(x) ** 2 + 2 * math.cos(x) * math.sin(y) + math.sin(y) ** 2

    h = 1e-4
    return (f(x0 + h, y0 + h) - f(x0 + h, y0 - h) - f(x0 - h, y0 + h) + f(x0 - h, y0 - h)) / (4 * h * h)
