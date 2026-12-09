"""ข้อ 20 — y = sin(kx)cos³x (k = 2): y′ = k cos(kx)cos³x − 3 sin(kx)cos²x sin x.

The answer is y′ at x = 0.3, 0.8, 1.2. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 2.0}
XS = (0.3, 0.8, 1.2)
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]
TOL = 1e-6


def _y(k=2.0):
    return lambda x: math.sin(k * x) * math.cos(x) ** 3


def solve(k=2.0):
    return tuple(k * math.cos(k * x) * math.cos(x) ** 3 - 3 * math.sin(k * x) * math.cos(x) ** 2 * math.sin(x) for x in XS)


def check(k=2.0):
    return tuple(deriv(_y(k), x) for x in XS)


ANSWER = solve()
