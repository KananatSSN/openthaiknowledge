"""ข้อ 17 — y = 12x^{3/2} + sec x + bˣ + log₅ x (b = 7): y′ = 18√x + sec x tan x + bˣ ln b + 1/(x ln 5).

The answer is y′ at x = 0.5, 1.0, 1.4. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 7.0}
XS = (0.5, 1.0, 1.4)
VARIANTS = [{"b": 2.0}, {"b": 10.0}, {"b": 0.5}]
TOL = 1e-6


def _y(b=7.0):
    return lambda x: 12 * x ** 1.5 + 1 / math.cos(x) + b ** x + math.log(x) / math.log(5)


def solve(b=7.0):
    return tuple(18 * math.sqrt(x) + math.tan(x) / math.cos(x) + b ** x * math.log(b) + 1 / (x * math.log(5)) for x in XS)


def check(b=7.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
