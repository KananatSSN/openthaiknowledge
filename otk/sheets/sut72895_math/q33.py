"""ข้อ 33 — ความชันของ z = e^{xy} + xy ในทิศแกน x ที่ (0.0, 1.0): f_x = y e^{xy} + y = 2. ``check``: central difference."""

import math

PARAMS = {"point": (0.0, 1.0)}
ANSWER = 2.0
VARIANTS = [{"point": (1.0, 1.0)}, {"point": (2.0, -1.0)}, {"point": (0.5, 0.3)}]
TOL = 1e-7


def solve(point=(0.0, 1.0)):
    x, y = point
    return y * math.exp(x * y) + y


def check(point=(0.0, 1.0)):
    def f(x, y):
        return math.exp(x * y) + x * y

    x, y = point
    h = 1e-5
    return (f(x + h, y) - f(x - h, y)) / (2 * h)
