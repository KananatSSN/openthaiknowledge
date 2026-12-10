"""ข้อ 17 — y = x^{k sec x/ln x} (k = 1) = e^{k sec x}, so y′ = k e^{k sec x} sec x tan x.

The answer is y′ at x = 0.5, 1.2, 1.4. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 1.0}
XS = (0.5, 1.2, 1.4)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-6


def _y(k=1.0):
    return lambda x: x ** (k / math.cos(x) / math.log(x))


def solve(k=1.0):
    return tuple(k * math.exp(k / math.cos(x)) * math.tan(x) / math.cos(x) for x in XS)


def check(k=1.0):
    return tuple(deriv(_y(k), x) for x in XS)


ANSWER = solve()
