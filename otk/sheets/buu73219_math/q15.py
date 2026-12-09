"""ข้อ 15 — y = 1/π + √e is a constant, so dy/dx = 0. The answer is 0. ``check`` differences y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 1 / math.pi + math.sqrt(math.e)}
ANSWER = 0.0
VARIANTS = [{"c": 2.0}, {"c": -5.0}, {"c": math.pi}]
TOL = 1e-9


def solve(c=1 / math.pi + math.sqrt(math.e)):
    return 0.0


def check(c=1 / math.pi + math.sqrt(math.e)):
    return deriv(lambda x: c, 0.7)
