"""ข้อ 26 — lim_{x→0}(1 + sin x)^{k/x} (k = 2) = e^k = e².

The answer is the limit. ``check`` evaluates the expression next to the point (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 2.0}
ANSWER = math.e ** 2
VARIANTS = [{"k": 1.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-6


def solve(k=2.0):
    return math.exp(k)


def check(k=2.0):
    return near(lambda x: math.exp(k / x * math.log1p(math.sin(x))), 0.0)
