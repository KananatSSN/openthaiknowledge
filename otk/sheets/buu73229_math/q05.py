"""ข้อ 5 — lim_{x→a}(a − x)/(c − √(x − 1)) with c = √(a − 1) (a = 5, c = 2): rationalize: (a − x)(c + √(x − 1))/(c² − x + 1) = c + √(x − 1) → 2c = 4.

The answer is 2√(a − 1). ``check`` evaluates around a (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"a": 5.0}
ANSWER = 4.0
VARIANTS = [{"a": 10.0}, {"a": 2.0}, {"a": 17.0}]
TOL = 1e-8


def solve(a=5.0):
    return 2 * math.sqrt(a - 1)


def check(a=5.0):
    c = math.sqrt(a - 1)
    return near(lambda x: (a - x) / (c - math.sqrt(x - 1)), a)
