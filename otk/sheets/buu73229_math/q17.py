"""ข้อ 17 — y = (arctan x)^{kx} (k = 1): ln y = kx ln arctan x, y′ = y·k(ln arctan x + x/((1 + x²)arctan x)).

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 1.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-6


def _y(k=1.0):
    return lambda x: math.atan(x) ** (k * x)


def solve(k=1.0):
    return tuple(math.atan(x) ** (k * x) * k * (math.log(math.atan(x)) + x / ((1 + x * x) * math.atan(x))) for x in XS)


def check(k=1.0):
    return tuple(deriv(_y(k), x) for x in XS)


ANSWER = solve()
