"""ข้อ 16 — u_xy = e^{ax+by} (a = 2, b = 1): integrating in y then x, u = e^{ax+by}/(ab) + f(x) + g(y) = (1/2)e^{2x+y} + f(x) + g(y).

The answer is the coefficient 1/(ab) = 1/2. ``check`` takes the mixed partial of e^{ax+by} by central differences and
divides.
"""

import math

PARAMS = {"a": 2.0, "b": 1.0}
ANSWER = 0.5
VARIANTS = [{"a": 1.0}, {"b": 3.0}, {"a": -1.0, "b": 2.0}]
TOL = 1e-6


def solve(a=2.0, b=1.0):
    return 1 / (a * b)


def check(a=2.0, b=1.0):
    h, x, y = 1e-4, 0.2, 0.1

    def e(x, y):
        return math.exp(a * x + b * y)

    mixed = (e(x + h, y + h) - e(x + h, y - h) - e(x - h, y + h) + e(x - h, y - h)) / (4 * h * h)
    return e(x, y) / mixed
