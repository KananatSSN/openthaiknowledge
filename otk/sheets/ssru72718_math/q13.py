"""ข้อ 13 — lim_{x→0}(cos²x − 1)/(x sin(x/k)) (k = 1) = lim −k sin²x/(x·x) … = −k = −1.

The answer is the limit. ``check`` evaluates the expression next to the point (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 1.0}
ANSWER = -1.0
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
TOL = 1e-6


def solve(k=1.0):
    return -k


def check(k=1.0):
    return near(lambda x: (math.cos(x) ** 2 - 1) / (x * math.sin(x / k)), 0.0)
