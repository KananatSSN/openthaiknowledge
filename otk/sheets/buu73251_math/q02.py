"""ข้อ 2 — dy/dx = (y + √(x² − y²))/x: homogeneous, x v′ = √(1 − v²), arcsin v = ln|x| + C, y = x sin(ln|x| + C)
(and the singular solutions y = ±x).

The answer is C for the solution through (1, y₁) with y₁ = 1/2: arcsin(1/2) = π/6. ``check`` integrates from (1, y₁) with
RK4 and reads C = arcsin(y/x) − ln x at x = 1.5.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"y1": 0.5}
ANSWER = math.pi / 6
VARIANTS = [{"y1": 0.0}, {"y1": -0.3}, {"y1": 0.2}]
TOL = 1e-7


def solve(y1=0.5):
    return math.asin(y1)


def check(y1=0.5):
    x = 1.5
    y = rk4(lambda x, s: [(s[0] + math.sqrt(x * x - s[0] ** 2)) / x], 1.0, [y1], x)[0]
    return math.asin(y / x) - math.log(x)
