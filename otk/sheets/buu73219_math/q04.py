"""ข้อ 4 — lim_{x→a}(x − a)/(x − a) (a = 1): the quotient is 1 for every x ≠ a, so the limit is 1.

The answer is 1. ``check`` evaluates around x = a (buu73217 ``_num.near``).
"""

from otk.sheets.buu73217_math._num import near

PARAMS = {"a": 1.0}
ANSWER = 1.0
VARIANTS = [{"a": 0.0}, {"a": -3.0}, {"a": 7.0}]
TOL = 1e-9


def solve(a=1.0):
    return 1.0


def check(a=1.0):
    return near(lambda x: (x - a) / (x - a), a)
