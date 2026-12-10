"""ข้อ 6 — f = cos x·g(x), g′(0) = 5: f′(0) = −sin 0·g(0) + cos 0·g′(0) = g′(0) = 5 (whatever g(0) is).

The answer is the value. ``check`` differences f for a sample g with g′(0) = d and g(0) = 7 numerically (buu73217 ``_num``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"d": 5.0}
ANSWER = 5.0
VARIANTS = [{"d": 0.0}, {"d": -2.0}, {"d": 1.5}]
TOL = 1e-7


def solve(d=5.0):
    return d


def check(d=5.0):
    return deriv(lambda x: math.cos(x) * (7 + d * x + 3 * x * x), 0.0)
