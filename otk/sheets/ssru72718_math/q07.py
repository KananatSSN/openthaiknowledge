"""ข้อ 7 — f = sin²x: f′ = sin 2x, f′(π/12) = sin(π/6) = 1/2.

The answer is the value. ``check`` differences f numerically (buu73217 ``_num``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": math.pi / 12}
ANSWER = 0.5
VARIANTS = [{"a": 0.0}, {"a": math.pi / 4}, {"a": 1.0}]
TOL = 1e-7


def solve(a=math.pi / 12):
    return math.sin(2 * a)


def check(a=math.pi / 12):
    return deriv(lambda x: math.sin(x) ** 2, a)
