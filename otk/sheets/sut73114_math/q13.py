"""ข้อ 13–14 — c ใน y² = 2a x² ln|x| + c x² สำหรับ y(x₀) = y₀ (a = 1; ข้อ 13: y(1) = 2 → c = 4).

c = y₀²/x₀² − 2a ln|x₀|. With x₀ = 1 the printed form y² = 2x² ln|x| + c gives the same c.
``check`` integrates with RK4 to another point and evaluates y²/x² − 2a ln x there.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"a": 1.0, "x0": 1.0, "y0": 2.0}
ANSWER = 4.0
VARIANTS = [{"y0": 2 * math.sqrt(2)}, {"x0": 2.0}, {"a": 2.0, "y0": 1.0}]
TOL = 1e-8


def solve(a=1.0, x0=1.0, y0=2.0):
    return y0 * y0 / (x0 * x0) - 2 * a * math.log(abs(x0))


def check(a=1.0, x0=1.0, y0=2.0):
    x1 = x0 * 1.5
    y1 = rk4(lambda x, s: [s[0] / x + a * x / s[0]], x0, [y0], x1)[0]
    return y1 * y1 / (x1 * x1) - 2 * a * math.log(x1)
