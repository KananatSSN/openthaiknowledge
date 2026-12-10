"""ข้อ 2 — lim_{x→−2}(3x + 6)/(x³ − 4x + c) (c = 8): the denominator is c ≠ 0 at −2 and the numerator 0, so the limit is 0.

The answer is 0. ``check`` evaluates around −2 (buu73217 ``_num.near``).
"""

from otk.sheets.buu73217_math._num import near

PARAMS = {"c": 8.0}
ANSWER = 0.0
VARIANTS = [{"c": 1.0}, {"c": -5.0}, {"c": 20.0}]
TOL = 1e-8


def solve(c=8.0):
    return 0.0


def check(c=8.0):
    return near(lambda x: (3 * x + 6) / (x ** 3 - 4 * x + c), -2.0)
