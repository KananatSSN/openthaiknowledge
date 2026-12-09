"""ข้อ 7 — lim_{x→0}(√(x + 1) − c)/(x² − 1) (c = 5): continuous at 0, so (1 − c)/(−1) = c − 1 = 4.

The answer is c − 1. ``check`` evaluates around 0 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"c": 5.0}
ANSWER = 4.0
VARIANTS = [{"c": 1.0}, {"c": 2.0}, {"c": -3.0}]
TOL = 1e-8


def solve(c=5.0):
    return c - 1


def check(c=5.0):
    return near(lambda x: (math.sqrt(x + 1) - c) / (x * x - 1), 0.0)
