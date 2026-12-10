"""ข้อ 17–18 — c ใน y = (kx + c) sin x สำหรับ y(x₀) = y₀ (k = 1; ข้อ 17: y(−π/2) = 0 → c = π/2).

c = y₀/sin x₀ − k x₀. ``check`` integrates with RK4 to another point and evaluates y/sin x − kx there.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"k": 1.0, "x0": -math.pi / 2, "y0": 0.0}
ANSWER = math.pi / 2
VARIANTS = [{"x0": math.pi / 2}, {"y0": 1.0}, {"k": 2.0, "y0": -1.0}]
TOL = 1e-8


def solve(k=1.0, x0=-math.pi / 2, y0=0.0):
    return y0 / math.sin(x0) - k * x0


def check(k=1.0, x0=-math.pi / 2, y0=0.0):
    x1 = x0 * 0.6
    y1 = rk4(lambda x, s: [(math.cos(x) * s[0] + k * math.sin(x) ** 2) / math.sin(x)], x0, [y0], x1)[0]
    return y1 / math.sin(x1) - k * x1
