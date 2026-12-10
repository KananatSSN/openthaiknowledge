"""ข้อ 5 — lim_{x→a}(x² − 2ax + a²)/(x² − a²) (a = 3) = lim (x − a)/(x + a) = 0.

The answer is 0. ``check`` evaluates around x = a (buu73217 ``_num.near``).
"""

from otk.sheets.buu73217_math._num import near

PARAMS = {"a": 3.0}
ANSWER = 0.0
VARIANTS = [{"a": 1.0}, {"a": -2.0}, {"a": 5.0}]
TOL = 1e-8


def solve(a=3.0):
    return 0.0


def check(a=3.0):
    return near(lambda x: (x * x - 2 * a * x + a * a) / (x * x - a * a), a)
