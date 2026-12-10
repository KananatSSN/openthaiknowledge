"""ข้อ 19 — y = e^{kx} + c at x = 0 (k = 3, c = 2): y(0) = 1 + c = 3, y′(0) = k = 3: tangent y = 3x + 3, normal y = −x/3 + 3.

The answer is ((3, 3), (−1/3, 3)). ``check`` differences y numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 3.0, "c": 2.0}
ANSWER = ((3.0, 3.0), (-1 / 3, 3.0))
VARIANTS = [{"k": 1.0}, {"c": 0.0}, {"k": -2.0, "c": 5.0}]
TOL = 1e-8


def solve(k=3.0, c=2.0):
    return ((k, 1 + c), (-1 / k, 1 + c))


def check(k=3.0, c=2.0):
    def y(x):
        return math.exp(k * x) + c

    m = deriv(y, 0.0)
    return ((m, y(0.0) - 0.0), (-1 / m, y(0.0)))
