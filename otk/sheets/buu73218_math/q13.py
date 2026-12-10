"""ข้อ 13 — y = √(x³ + c)(x² − 1) (c = 5): y′ = 3x²(x² − 1)/(2√(x³ + c)) + 2x√(x³ + c) = x(7x³ − 3x + 4c)/(2√(x³ + c)).

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 5.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"c": 1.0}, {"c": 10.0}, {"c": 2.0}]
TOL = 1e-6


def _y(c=5.0):
    return lambda x: math.sqrt(x ** 3 + c) * (x * x - 1)


def solve(c=5.0):
    return tuple(x * (7 * x ** 3 - 3 * x + 4 * c) / (2 * math.sqrt(x ** 3 + c)) for x in XS)


def check(c=5.0):
    return tuple(deriv(_y(c), x) for x in XS)


ANSWER = solve()
