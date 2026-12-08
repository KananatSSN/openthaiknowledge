"""ข้อ 9 — ชนิดของสมการ y′ = a sec(y/x) + b y/x + c x (a = 1, b = 1, c = 0).

With c = 0 the right side is a function of y/x alone: homogeneous (and, with a ≠ 0,
neither linear nor separable). With a = 0 it is linear in y; otherwise none of these.

``check`` tests the properties numerically: f(tx, ty) = f(x, y) (homogeneous) and
zero second differences in y (linear).
"""

import math

PARAMS = {"a": 1.0, "b": 1.0, "c": 0.0}
ANSWER = "homogeneous"
VARIANTS = [{"a": 2.0}, {"a": 0.0, "c": 1.0}, {"c": 1.0}]


def solve(a=1.0, b=1.0, c=0.0):
    if a == 0:
        return "linear"
    return "homogeneous" if c == 0 else "none"


def check(a=1.0, b=1.0, c=0.0):
    def f(x, y):
        return a / math.cos(y / x) + b * y / x + c * x

    pts = [(1.0, 0.3), (1.5, -0.4), (2.0, 1.1)]
    linear = all(abs(f(x, y + 0.1) - 2 * f(x, y) + f(x, y - 0.1)) < 1e-9 for x, y in pts)
    homogeneous = all(abs(f(3 * x, 3 * y) - f(x, y)) < 1e-9 for x, y in pts)
    if linear:
        return "linear"
    return "homogeneous" if homogeneous else "none"
