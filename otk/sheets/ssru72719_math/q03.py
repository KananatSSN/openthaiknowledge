"""ข้อ 1.3 — ∫f dx = x cos x + C, so f = cos x − x sin x: f(a) at a = 0 is 1.

The answer is f(a). ``check`` differences x cos x numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 0.0}
ANSWER = 1.0
VARIANTS = [{"a": 1.0}, {"a": math.pi}, {"a": -0.5}]
TOL = 1e-8


def solve(a=0.0):
    return math.cos(a) - a * math.sin(a)


def check(a=0.0):
    return deriv(lambda x: x * math.cos(x), a)
