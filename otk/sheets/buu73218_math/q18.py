"""ข้อ 18 — y = (sin x)^{x³ + c} (c = 1): ln y = (x³ + c) ln sin x, so y′ = y(3x² ln sin x + (x³ + c)cot x).

The answer is y′ at x = 0.5, 1.0, 1.4. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 1.0}
XS = (0.5, 1.0, 1.4)
VARIANTS = [{"c": 0.0}, {"c": 2.0}, {"c": -0.5}]
TOL = 1e-6


def _y(c=1.0):
    return lambda x: math.sin(x) ** (x ** 3 + c)


def solve(c=1.0):
    return tuple(math.sin(x) ** (x ** 3 + c) * (3 * x * x * math.log(math.sin(x)) + (x ** 3 + c) / math.tan(x)) for x in XS)


def check(c=1.0):
    return tuple(deriv(_y(c), x) for x in XS)


ANSWER = solve()
