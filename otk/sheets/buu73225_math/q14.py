"""ข้อ 14 — y = e^{a − kx} (a = 4, k = 2): y‴ = −k³e^{a − kx}; at x = a/k = 2 it is −k³ = −8.

The answer is −8. ``check`` differentiates numerically three times (a second derivative of a first derivative).
"""

import math

from otk.sheets.buu73217_math._num import deriv, deriv2

PARAMS = {"a": 4.0, "k": 2.0}
ANSWER = -8.0
VARIANTS = [{"k": 1.0}, {"a": 6.0}, {"a": 1.0, "k": 0.5}]
TOL = 1e-5


def solve(a=4.0, k=2.0):
    return -k ** 3 * math.exp(a - k * 2.0)


def check(a=4.0, k=2.0):
    return deriv2(lambda x: deriv(lambda s: math.exp(a - k * s), x, 1e-3), 2.0, 1e-2)
