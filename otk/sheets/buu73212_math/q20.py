"""ข้อ 20 — y = πx + tan(e^{a x − 1}) (a = 2): y′ = π + a e^{a x − 1} sec²(e^{a x − 1}).

The answer is y′ at x = 0.0, 0.3, 0.6. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 2.0}
XS = (0.0, 0.3, 0.6)
VARIANTS = [{"a": 1.0}, {"a": 0.5}, {"a": 1.5}]
TOL = 1e-6


def _y(a=2.0):
    return lambda x: math.pi * x + math.tan(math.exp(a * x - 1))


def solve(a=2.0):
    return tuple(math.pi + a * math.exp(a * x - 1) / math.cos(math.exp(a * x - 1)) ** 2 for x in XS)


def check(a=2.0):
    return tuple(deriv(_y(a), x) for x in XS)


ANSWER = solve()
