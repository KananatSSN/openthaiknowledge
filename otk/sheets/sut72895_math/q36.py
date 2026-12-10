"""ข้อ 36 — f_xy ของ e^{xy} + x ln y + y ln x ที่ (x₀, y₀) = (1, 1): e^{xy}(1 + xy) + 1/y + 1/x = 2e + 2.

``check`` takes a mixed central difference.
"""

import math

PARAMS = {"x0": 1.0, "y0": 1.0}
ANSWER = 2 * math.e + 2
VARIANTS = [{"x0": 2.0}, {"y0": 0.5}, {"x0": 0.7, "y0": 1.3}]
TOL = 1e-5


def solve(x0=1.0, y0=1.0):
    return math.exp(x0 * y0) * (1 + x0 * y0) + 1 / y0 + 1 / x0


def check(x0=1.0, y0=1.0):
    def f(x, y):
        return math.exp(x * y) + x * math.log(y) + y * math.log(x)

    h = 1e-4
    return (f(x0 + h, y0 + h) - f(x0 + h, y0 - h) - f(x0 - h, y0 + h) + f(x0 - h, y0 - h)) / (4 * h * h)
