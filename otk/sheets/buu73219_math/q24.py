"""ข้อ 24 — y = ln x at x = a (a = 2): y′ = 1/a, so the tangent is y = ln a + (x − a)/a and the normal y = ln a − a(x − a).

The answer is ((tangent slope, intercept), (normal slope, intercept)) = ((1/2, ln 2 − 1), (−2, ln 2 + 4)). ``check``
differences ln numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 2.0}
ANSWER = ((0.5, math.log(2) - 1), (-2.0, math.log(2) + 4))
VARIANTS = [{"a": 1.0}, {"a": 5.0}, {"a": 0.5}]
TOL = 1e-8


def solve(a=2.0):
    return ((1 / a, math.log(a) - 1), (-a, math.log(a) + a * a))


def check(a=2.0):
    m = deriv(math.log, a)
    y0 = math.log(a)
    return ((m, y0 - m * a), (-1 / m, y0 + a / m))
