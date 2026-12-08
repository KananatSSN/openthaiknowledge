"""ข้อ 11–12 — ค่า c ใน sin(y/x) − a ln|x| = c สำหรับ y(x₀) = y₀ (a = 1; ข้อ 11: y(1) = π/2).

c = sin(y₀/x₀) − a ln x₀: 1 for y(1) = π/2 and −1 for y(e) = 0 (ข้อ 12).
``check`` integrates x as a function of v = y/x (dx/dv = x cos v / a, regular even where
sec v is not, as at y(1) = π/2) with RK4 and evaluates the invariant at the far end.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"a": 1.0, "x0": 1.0, "y0": math.pi / 2}
ANSWER = 1.0
VARIANTS = [{"x0": math.e, "y0": 0.0}, {"y0": 0.5}, {"a": 2.0, "x0": 2.0, "y0": 1.0}]
TOL = 1e-8


def solve(a=1.0, x0=1.0, y0=math.pi / 2):
    return math.sin(y0 / x0) - a * math.log(x0)


def check(a=1.0, x0=1.0, y0=math.pi / 2):
    v0 = y0 / x0
    v1 = v0 - 0.3
    x1 = rk4(lambda v, s: [s[0] * math.cos(v) / a], v0, [x0], v1)[0]
    return math.sin(v1) - a * math.log(x1)
