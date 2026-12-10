"""ข้อ 11 — y = 1/2 + u², u = sin(3w), w = bˣ (b = 5): y′ = 2u·3cos(3w)·bˣ ln b = 3bˣ ln b sin(6bˣ).

The answer is y′ at x = -0.5, 0.0, 0.3. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 5.0}
XS = (-0.5, 0.0, 0.3)
VARIANTS = [{"b": 2.0}, {"b": 3.0}, {"b": 0.5}]
TOL = 1e-6


def _y(b=5.0):
    return lambda x: 0.5 + math.sin(3 * b ** x) ** 2


def solve(b=5.0):
    return tuple(3 * b ** x * math.log(b) * math.sin(6 * b ** x) for x in XS)


def check(b=5.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
