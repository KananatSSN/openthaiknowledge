"""ข้อ 1 — ชนิดของสมการ y′ = y/x + b x sin x + c (y/x)² (จาก x²y′ − xy = x³ sin x: b = 1, c = 0).

With c = 0 the equation is linear in y; with b = 0 it is a function of y/x alone
(homogeneous); with both it is neither. ``check`` tests linearity (second differences in y)
and homogeneity (f(tx, ty) = f(x, y)) numerically, linearity first.
"""

import math

PARAMS = {"b": 1.0, "c": 0.0}
ANSWER = "linear"
VARIANTS = [{"b": 0.0, "c": 1.0}, {"c": 1.0}, {"b": 3.0}]


def solve(b=1.0, c=0.0):
    if c == 0:
        return "linear"
    return "homogeneous" if b == 0 else "none"


def check(b=1.0, c=0.0):
    def f(x, y):
        return y / x + b * x * math.sin(x) + c * (y / x) ** 2

    pts = [(1.0, 0.3), (1.5, -0.4), (2.0, 1.1)]
    if all(abs(f(x, y + 0.1) - 2 * f(x, y) + f(x, y - 0.1)) < 1e-9 for x, y in pts):
        return "linear"
    return "homogeneous" if all(abs(f(3 * x, 3 * y) - f(x, y)) < 1e-9 for x, y in pts) else "none"
