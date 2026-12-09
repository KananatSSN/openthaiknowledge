"""ข้อ 15 (digest 19) — lim_{x→0} 3x³/(2eˣ − 2 − 2x): the denominator ≈ x², so the quotient ≈ 3x → 0.

The answer is 0. ``check`` evaluates around 0 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 3.0}
ANSWER = 0.0
VARIANTS = [{"k": 1.0}, {"k": -2.0}, {"k": 10.0}]
TOL = 1e-6


def solve(k=3.0):
    return 0.0


def check(k=3.0):
    return near(lambda x: k * x ** 3 / (2 * (math.expm1(x) - x)), 0.0)
