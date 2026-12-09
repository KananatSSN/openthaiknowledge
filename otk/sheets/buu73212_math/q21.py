"""ข้อ 21 — y = b^{sin x} + log₂(x³ + 4x) (b = 2): y′ = b^{sin x} ln b cos x + (3x² + 4)/((x³ + 4x) ln 2).

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 2.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"b": 3.0}, {"b": 10.0}, {"b": 0.5}]
TOL = 1e-6


def _y(b=2.0):
    return lambda x: b ** math.sin(x) + math.log(x ** 3 + 4 * x) / math.log(2)


def solve(b=2.0):
    return tuple(b ** math.sin(x) * math.log(b) * math.cos(x) + (3 * x * x + 4) / ((x ** 3 + 4 * x) * math.log(2)) for x in XS)


def check(b=2.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
