"""ข้อ 21 — y = b^{tan x} + log₂(x³ + 1) − e^{sin x} (b = 3): y′ = b^{tan x} ln b sec²x + 3x²/((x³ + 1) ln 2) − e^{sin x}cos x.

The answer is y′ at x = 0.2, 0.6, 1.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 3.0}
XS = (0.2, 0.6, 1.0)
VARIANTS = [{"b": 2.0}, {"b": 5.0}, {"b": 0.5}]
TOL = 1e-6


def _y(b=3.0):
    return lambda x: b ** math.tan(x) + math.log(x ** 3 + 1) / math.log(2) - math.exp(math.sin(x))


def solve(b=3.0):
    return tuple(b ** math.tan(x) * math.log(b) / math.cos(x) ** 2 + 3 * x * x / ((x ** 3 + 1) * math.log(2)) - math.exp(math.sin(x)) * math.cos(x) for x in XS)


def check(b=3.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
