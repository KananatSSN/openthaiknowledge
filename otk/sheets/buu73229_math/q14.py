"""ข้อ 14 — y = 2cot x + e^{tan x}/k + sinh x (k = 3): y′ = −2csc²x + e^{tan x}sec²x/k + cosh x.

The answer is y′ at x = 0.5, 1.0, 1.3. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 3.0}
XS = (0.5, 1.0, 1.3)
VARIANTS = [{"k": 1.0}, {"k": -2.0}, {"k": 0.5}]
TOL = 1e-6


def _y(k=3.0):
    return lambda x: 2 / math.tan(x) + math.exp(math.tan(x)) / k + math.sinh(x)


def solve(k=3.0):
    return tuple(-2 / math.sin(x) ** 2 + math.exp(math.tan(x)) / (k * math.cos(x) ** 2) + math.cosh(x) for x in XS)


def check(k=3.0):
    return tuple(deriv(_y(k), x) for x in XS)


ANSWER = solve()
