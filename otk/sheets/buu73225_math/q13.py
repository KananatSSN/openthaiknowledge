"""ข้อ 13 — y = e^{csc x} ln(x² + c) (c = 1): y′ = e^{csc x}(2x/(x² + c) − ln(x² + c) csc x cot x).

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 1.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"c": 2.0}, {"c": 4.0}, {"c": 0.5}]
TOL = 1e-6


def _y(c=1.0):
    return lambda x: math.exp(1 / math.sin(x)) * math.log(x * x + c)


def solve(c=1.0):
    return tuple(math.exp(1 / math.sin(x)) * (2 * x / (x * x + c) - math.log(x * x + c) / (math.sin(x) * math.tan(x))) for x in XS)


def check(c=1.0):
    return tuple(deriv(_y(c), x) for x in XS)


ANSWER = solve()
