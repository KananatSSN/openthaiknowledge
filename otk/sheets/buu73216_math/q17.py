"""ข้อ 17 — cos x + sin y = 1: implicitly −sin x + cos y·y′ = 0, y′ = sin x/cos y; at (0, 0) y′ = 0.

Evaluated on the branch through (0, 0), y = arcsin(1 − cos x), at x = x₀ (x₀ = 0). ``check`` differences that branch.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"x0": 0.0}
ANSWER = 0.0
VARIANTS = [{"x0": 0.5}, {"x0": 1.0}, {"x0": -0.7}]
TOL = 1e-7


def solve(x0=0.0):
    y0 = math.asin(1 - math.cos(x0))
    return math.sin(x0) / math.cos(y0)


def check(x0=0.0):
    return deriv(lambda x: math.asin(1 - math.cos(x)), x0, 1e-3)
