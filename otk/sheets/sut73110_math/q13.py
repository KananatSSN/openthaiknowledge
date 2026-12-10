"""ข้อ 13–14 — c ใน y²/2 + k cos x = c สำหรับ y(x₀) = y₀ (k = 1; ข้อ 13: y(π/3) = 1 → 1/2 + 1/2 = 1).

``check`` integrates with RK4 to another point and evaluates the invariant there.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"k": 1.0, "x0": math.pi / 3, "y0": 1.0}
ANSWER = 1.0
VARIANTS = [{"x0": math.pi}, {"y0": 2.0}, {"k": 2.0, "y0": 3.0}]
TOL = 1e-8


def solve(k=1.0, x0=math.pi / 3, y0=1.0):
    return y0 * y0 / 2 + k * math.cos(x0)


def check(k=1.0, x0=math.pi / 3, y0=1.0):
    x1 = x0 - 0.2
    y1 = rk4(lambda x, s: [k * math.sin(x) / s[0]], x0, [y0], x1)[0]
    return y1 * y1 / 2 + k * math.cos(x1)
