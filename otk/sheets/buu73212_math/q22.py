"""ข้อ 22 — f(x) = sin(x³ + c) (c = 1): f′ = 3x² cos(x³ + c), f″ = 6x cos(x³ + c) − 9x⁴ sin(x³ + c).

The answer is f″ at x = 0.5, 1.0. ``check`` differentiates twice numerically (buu73217 ``_num.deriv2``).
"""

import math

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"c": 1.0}
XS = (0.5, 1.0)
VARIANTS = [{"c": 0.0}, {"c": 2.0}, {"c": -1.0}]
TOL = 1e-6


def solve(c=1.0):
    return tuple(6 * x * math.cos(x ** 3 + c) - 9 * x ** 4 * math.sin(x ** 3 + c) for x in XS)


def check(c=1.0):
    return tuple(deriv2(lambda x: math.sin(x ** 3 + c), x, 1e-3) for x in XS)


ANSWER = solve()
