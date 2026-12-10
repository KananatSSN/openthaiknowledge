"""ข้อ 24 — ประมาณ √((a + dx)² + (b + dy)²) at (a, b) = (6, 8), (dx, dy) = (0.1, −0.2): f = 10, f_x = a/10, f_y = b/10, so
10 + (0.6 − 1.6)/10 = 9.9.

The answer is 9.9. ``check`` uses numeric partial derivatives at (a, b).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 6.0, "b": 8.0, "dx": 0.1, "dy": -0.2}
ANSWER = 9.9
VARIANTS = [{"dx": 0.3}, {"dy": 0.1}, {"a": 3.0, "b": 4.0}]
TOL = 1e-9


def solve(a=6.0, b=8.0, dx=0.1, dy=-0.2):
    r = math.hypot(a, b)
    return r + (a * dx + b * dy) / r


def check(a=6.0, b=8.0, dx=0.1, dy=-0.2):
    fx = deriv(lambda x: math.hypot(x, b), a)
    fy = deriv(lambda y: math.hypot(a, y), b)
    return math.hypot(a, b) + fx * dx + fy * dy
