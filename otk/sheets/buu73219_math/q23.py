"""ข้อ 23 — y = (√x − c)^{x²} (c = 2, x > c²): ln y = x² ln(√x − c), so y′ = y(2x ln(√x − c) + x²/(2√x(√x − c))).

The answer is y′ at x = 5.0, 5.5, 6.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 2.0}
XS = (5.0, 5.5, 6.0)
VARIANTS = [{"c": 1.0}, {"c": 1.5}, {"c": 0.5}]
TOL = 1e-6


def _y(c=2.0):
    return lambda x: (math.sqrt(x) - c) ** (x * x)


def solve(c=2.0):
    return tuple((math.sqrt(x) - c) ** (x * x) * (2 * x * math.log(math.sqrt(x) - c) + x * x / (2 * math.sqrt(x) * (math.sqrt(x) - c))) for x in XS)


def check(c=2.0):
    return tuple(deriv(_y(c), x) for x in XS)


ANSWER = solve()
