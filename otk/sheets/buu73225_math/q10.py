"""ข้อ 10 — y = arccot x − ∛x − log_b x (b = 2): y′ = −1/(1 + x²) − 1/(3x^{2/3}) − 1/(x ln b).

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 2.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"b": 10.0}, {"b": 3.0}, {"b": 0.5}]
TOL = 1e-6


def _y(b=2.0):
    return lambda x: math.pi / 2 - math.atan(x) - x ** (1 / 3) - math.log(x) / math.log(b)


def solve(b=2.0):
    return tuple(-1 / (1 + x * x) - 1 / (3 * x ** (2 / 3)) - 1 / (x * math.log(b)) for x in XS)


def check(b=2.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
