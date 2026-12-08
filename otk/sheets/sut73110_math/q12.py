"""ข้อ 12 — ผลเฉลยทั่วไปของ (csc x) y y′ = k (k = 1): y dy = k sin x dx, so y²/2 + k cos x = c.

The answer is the coefficients of (y², cos x): (1/2, k) = (1/2, 1). ``check`` integrates one
solution with RK4 and measures the cos x coefficient that keeps y²/2 + K cos x constant.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"k": 1.0}
ANSWER = (0.5, 1.0)
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": -1.0}]
TOL = 1e-8


def solve(k=1.0):
    return (0.5, k)


def check(k=1.0):
    x0, y0, x1 = 1.0, 2.0, 1.6
    y1 = rk4(lambda x, s: [k * math.sin(x) / s[0]], x0, [y0], x1)[0]
    return (0.5, -(y1 * y1 / 2 - y0 * y0 / 2) / (math.cos(x1) - math.cos(x0)))
