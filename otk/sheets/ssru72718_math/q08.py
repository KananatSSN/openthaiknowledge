"""ข้อ 8 — f = arctan x: f′ = 1/(1 + x²), f″ = −2x/(1 + x²)², f″(1) = −1/2.

The answer is the value. ``check`` differences f twice numerically (buu73217 ``_num``).
"""

import math

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"a": 1.0}
ANSWER = -0.5
VARIANTS = [{"a": 0.0}, {"a": 2.0}, {"a": -0.5}]
TOL = 1e-7


def solve(a=1.0):
    return -2 * a / (1 + a * a) ** 2


def check(a=1.0):
    return deriv2(math.atan, a, 1e-3)
