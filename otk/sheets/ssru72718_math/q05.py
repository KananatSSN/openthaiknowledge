"""ข้อ 5 — f = (e^{kx} − e^{−kx})/2 (k = 2): f′ = k(e^{kx} + e^{−kx})/2, f′(0) = k = 2.

The answer is the value. ``check`` differences f numerically (buu73217 ``_num``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 2.0}
ANSWER = 2.0
VARIANTS = [{"k": 1.0}, {"k": -3.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return k


def check(k=2.0):
    return deriv(lambda x: (math.exp(k * x) - math.exp(-k * x)) / 2, 0.0)
