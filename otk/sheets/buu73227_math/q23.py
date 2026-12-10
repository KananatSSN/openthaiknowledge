"""ข้อ 23 — y = sin²x cos³x cot⁴2x/(x⁵ tan⁶x): by logarithmic differentiation
y′ = y(2cot x − 3tan x − 8/(sin 2x cos 2x) − 5/x − 12/sin 2x).

The answer is y′ at x = 0.3, 0.5, 0.6. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"p": 5}
XS = (0.3, 0.5, 0.6)
VARIANTS = [{"p": 1}, {"p": 2}, {"p": 0}]
TOL = 1e-6


def _y(p=5):
    return lambda x: math.sin(x) ** 2 * math.cos(x) ** 3 / math.tan(2 * x) ** 4 / (x ** p * math.tan(x) ** 6)


def solve(p=5):
    return tuple(math.sin(x) ** 2 * math.cos(x) ** 3 / math.tan(2 * x) ** 4 / (x ** p * math.tan(x) ** 6) * (2 / math.tan(x) - 3 * math.tan(x) - 8 / (math.sin(2 * x) * math.cos(2 * x)) - p / x - 12 / math.sin(2 * x)) for x in XS)


def check(p=5):
    return tuple(deriv(_y(p), x) for x in XS)


ANSWER = solve()
