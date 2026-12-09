"""ข้อ 3 — lim_{x→a}(√(x − 1) + 5)/(2x) (a = 5): continuous at a, so (√(a − 1) + 5)/(2a) = 7/10.

The answer is 7/10. ``check`` evaluates around x = a (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"a": 5.0}
ANSWER = 0.7
VARIANTS = [{"a": 2.0}, {"a": 10.0}, {"a": 1.5}]
TOL = 1e-8


def solve(a=5.0):
    return (math.sqrt(a - 1) + 5) / (2 * a)


def check(a=5.0):
    return near(lambda x: (math.sqrt(x - 1) + 5) / (2 * x), a)
