"""ข้อ 7–8 — ค่า c ใน y = −x/(a(ln x + c)) สำหรับ y(x₀) = y₀ (a = 1; ข้อ 7: y(1) = 1).

c = −x₀/(a y₀) − ln x₀: −1 for y(1) = 1 and 2 for y(1) = −1/2 (ข้อ 8).
``check`` integrates with RK4 to another point and evaluates −x/(a y) − ln x there.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"a": 1.0, "x0": 1.0, "y0": 1.0}
ANSWER = -1.0
VARIANTS = [{"y0": -0.5}, {"x0": 2.0}, {"a": 2.0, "y0": 0.5}]
TOL = 1e-8


def solve(a=1.0, x0=1.0, y0=1.0):
    return -x0 / (a * y0) - math.log(x0)


def check(a=1.0, x0=1.0, y0=1.0):
    x1 = x0 * 1.2
    y1 = rk4(lambda x, s: [s[0] / x + a * (s[0] / x) ** 2], x0, [y0], x1)[0]
    return -x1 / (a * y1) - math.log(x1)
