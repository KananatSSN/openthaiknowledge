"""ข้อ 14 — y = b^{ln x}/cos(2x) (b = 2): y′ = b^{ln x}(2x sin 2x + ln b cos 2x)/(x cos²2x).

The answer is y′ at x = 0.3, 0.5, 1.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 2.0}
XS = (0.3, 0.5, 1.0)
VARIANTS = [{"b": 3.0}, {"b": 10.0}, {"b": 0.5}]
TOL = 1e-6


def _y(b=2.0):
    return lambda x: b ** math.log(x) / math.cos(2 * x)


def solve(b=2.0):
    return tuple(b ** math.log(x) * (2 * x * math.sin(2 * x) + math.log(b) * math.cos(2 * x)) / (x * math.cos(2 * x) ** 2) for x in XS)


def check(b=2.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
