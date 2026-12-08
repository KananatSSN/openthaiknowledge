"""ข้อ 34 — ความชันของ z = e^{xy} + xy ในทิศแกน y ที่ (1.0, 0.0): f_y = x e^{xy} + x = 2. ``check``: central difference."""

import math

PARAMS = {"point": (1.0, 0.0)}
ANSWER = 2.0
VARIANTS = [{"point": (1.0, 1.0)}, {"point": (2.0, -1.0)}, {"point": (0.5, 0.3)}]
TOL = 1e-7


def solve(point=(1.0, 0.0)):
    x, y = point
    return x * math.exp(x * y) + x


def check(point=(1.0, 0.0)):
    def f(x, y):
        return math.exp(x * y) + x * y

    x, y = point
    h = 1e-5
    return (f(x, y + h) - f(x, y - h)) / (2 * h)
