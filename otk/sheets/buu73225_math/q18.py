"""ข้อ 18 — y = c + a sin x at x = 0 (c = 3, a = 4): y(0) = c, y′(0) = a: tangent y = 4x + 3, normal y = −x/4 + 3.

The answer is ((tangent slope, intercept), (normal slope, intercept)). ``check`` differences y numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 3.0, "a": 4.0}
ANSWER = ((4.0, 3.0), (-0.25, 3.0))
VARIANTS = [{"a": 1.0}, {"c": -2.0}, {"a": -2.0, "c": 1.0}]
TOL = 1e-8


def solve(c=3.0, a=4.0):
    return ((a, c), (-1 / a, c))


def check(c=3.0, a=4.0):
    m = deriv(lambda x: c + a * math.sin(x), 0.0)
    return ((m, c), (-1 / m, c))
