"""ข้อ 25 — lim_{x→0}(kx − sin kx)/(kx − tan kx) (k = 1) = (x³/6)/(−x³/3) = −1/2.

The answer is the limit. ``check`` evaluates the expression next to the point (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 1.0}
ANSWER = -0.5
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
TOL = 1e-6


def solve(k=1.0):
    return -0.5                             # unchanged by the scale k


def check(k=1.0):
    return near(lambda x: (k * x - math.sin(k * x)) / (k * x - math.tan(k * x)), 0.0)
