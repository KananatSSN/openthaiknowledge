"""ข้อ 22 — y = a x² − b ln x at x = 1 (a = 7, b = 4): y(1) = a, y′(1) = 2a − b = 10, so the tangent is y = 10x − 3 and the
normal y = −x/10 + 71/10.

The answer is ((tangent slope, intercept), (normal slope, intercept)) = ((10, −3), (−1/10, 71/10)). ``check`` differences y
numerically.
"""

import math

from ._num import deriv

PARAMS = {"a": 7.0, "b": 4.0}
ANSWER = ((10.0, -3.0), (-0.1, 7.1))
VARIANTS = [{"a": 1.0}, {"b": 0.0}, {"a": 3.0, "b": 1.0}]
TOL = 1e-8


def _lines(y0, m):
    return ((m, y0 - m), (-1 / m, y0 + 1 / m))


def solve(a=7.0, b=4.0):
    return _lines(a, 2 * a - b)


def check(a=7.0, b=4.0):
    def y(x):
        return a * x * x - b * math.log(x)

    return _lines(y(1.0), deriv(y, 1.0))
