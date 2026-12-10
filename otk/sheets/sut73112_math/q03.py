"""ข้อ 3–4 — ค่า c ใน y = cx − k x cos x สำหรับ y(x₀) = y₀ (k = 1; ข้อ 3: y(π/2) = π/2).

c = y₀/x₀ + k cos x₀: 1 for y(π/2) = π/2, and −2 for y(−π/2) = π (ข้อ 4).
``check`` integrates the equation with RK4 to another point and evaluates y/x + k cos x there.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"k": 1.0, "x0": math.pi / 2, "y0": math.pi / 2}
ANSWER = 1.0
VARIANTS = [{"x0": -math.pi / 2, "y0": math.pi}, {"y0": 1.0}, {"k": 2.0, "x0": 1.0}]
TOL = 1e-8


def solve(k=1.0, x0=math.pi / 2, y0=math.pi / 2):
    return y0 / x0 + k * math.cos(x0)


def check(k=1.0, x0=math.pi / 2, y0=math.pi / 2):
    x1 = x0 * 1.4
    y1 = rk4(lambda x, s: [s[0] / x + k * x * math.sin(x)], x0, [y0], x1)[0]
    return y1 / x1 + k * math.cos(x1)
