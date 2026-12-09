"""ข้อ 20 — y = 5/√x − bˣ + sec(x + 2) − sinh x (b = 3): y′ = −5/(2x^{3/2}) − bˣ ln b + sec(x + 2)tan(x + 2) − cosh x.

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 3.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"b": 2.0}, {"b": 10.0}, {"b": 0.5}]
TOL = 1e-6


def _y(b=3.0):
    return lambda x: 5 / math.sqrt(x) - b ** x + 1 / math.cos(x + 2) - math.sinh(x)


def solve(b=3.0):
    return tuple(-5 / (2 * x ** 1.5) - b ** x * math.log(b) + math.tan(x + 2) / math.cos(x + 2) - math.cosh(x) for x in XS)


def check(b=3.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
