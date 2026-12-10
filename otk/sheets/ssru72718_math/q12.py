"""ข้อ 12 — lim_{x→1}(√(x + c) − √(1 + c))/(x² − 1) (c = 3: (√(x + 3) − 2)/(x² − 1)): = lim 1/((√(x + 3) + 2)(x + 1)) = 1/8.

The answer is the limit. ``check`` evaluates the expression next to the point (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"c": 3.0}
ANSWER = 0.125
VARIANTS = [{"c": 8.0}, {"c": 0.0}, {"c": 15.0}]
TOL = 1e-6


def solve(c=3.0):
    return 1 / (2 * math.sqrt(1 + c) * 2)


def check(c=3.0):
    return near(lambda x: (math.sqrt(x + c) - math.sqrt(1 + c)) / (x * x - 1), 1.0)
