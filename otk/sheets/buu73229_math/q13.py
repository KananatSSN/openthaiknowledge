"""ข้อ 13 — y = (x² − √x)/x + 3eˣ − 1/x + c (c = 5) = x − x^{−1/2} + 3eˣ − 1/x + c: y′ = 1 + 1/(2x√x) + 3eˣ + 1/x².

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 5.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"c": 0.0}, {"c": -3.0}, {"c": 10.0}]
TOL = 1e-6


def _y(c=5.0):
    return lambda x: (x * x - math.sqrt(x)) / x + 3 * math.exp(x) - 1 / x + c


def solve(c=5.0):
    return tuple(1 + 1 / (2 * x * math.sqrt(x)) + 3 * math.exp(x) + 1 / x ** 2 for x in XS)


def check(c=5.0):
    return tuple(deriv(_y(c), x) for x in XS)


ANSWER = solve()
