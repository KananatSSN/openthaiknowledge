"""ข้อ 12 — lim_{x→−2}(|x − c| − (c + 2))/(x + 2) (c = 1): near −2, |x − c| = c − x, so the quotient is (−x − 2)/(x + 2) = −1.

The answer is −1. ``check`` evaluates around −2 (buu73217 ``_num.near``).
"""

from otk.sheets.buu73217_math._num import near

PARAMS = {"c": 1.0}
ANSWER = -1.0
VARIANTS = [{"c": 0.0}, {"c": 3.0}, {"c": -1.0}]
TOL = 1e-8


def solve(c=1.0):
    return -1.0 if c > -2 else 1.0


def check(c=1.0):
    return near(lambda x: (abs(x - c) - abs(-2 - c)) / (x + 2), -2.0)
