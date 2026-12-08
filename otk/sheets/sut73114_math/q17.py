"""ข้อ 17–18 — c ใน y = k x ln x + c x สำหรับ y(x₀) = y₀ (k = 1; ข้อ 17: y(1) = 0 → c = 0).

c = y₀/x₀ − k ln x₀. ``check`` integrates with RK4 to another point and evaluates y/x − k ln x.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"k": 1.0, "x0": 1.0, "y0": 0.0}
ANSWER = 0.0
VARIANTS = [{"y0": 1.0}, {"x0": 2.0}, {"k": 3.0, "y0": 2.0}]
TOL = 1e-8


def solve(k=1.0, x0=1.0, y0=0.0):
    return y0 / x0 - k * math.log(x0)


def check(k=1.0, x0=1.0, y0=0.0):
    x1 = x0 * 1.7
    y1 = rk4(lambda x, s: [s[0] / x + k], x0, [y0], x1)[0]
    return y1 / x1 - k * math.log(x1)
