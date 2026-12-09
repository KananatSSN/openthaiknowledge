"""ข้อ 23 — lim_{x→0} sin x/(x² + b x) (b = 3) = lim (sin x/x)·1/(x + b) = 1/b = 1/3.

The answer is 1/b. ``check`` evaluates around 0 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"b": 3.0}
ANSWER = 1 / 3
VARIANTS = [{"b": 1.0}, {"b": -2.0}, {"b": 0.5}]
TOL = 1e-8


def solve(b=3.0):
    return 1 / b


def check(b=3.0):
    return near(lambda x: math.sin(x) / (x * x + b * x), 0.0)
