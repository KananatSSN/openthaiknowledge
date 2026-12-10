"""ข้อ 9 — lim_{x→π/2} k(tan x − sec x) (k = 1) = k·lim (sin x − 1)/cos x = k·lim cos x/(−sin x) = 0 (L'Hôpital).

The answer is 0. ``check`` evaluates around π/2 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 1.0}
ANSWER = 0.0
VARIANTS = [{"k": 5.0}, {"k": -2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=1.0):
    return 0.0 * k


def check(k=1.0):
    return near(lambda x: k * (math.tan(x) - 1 / math.cos(x)), math.pi / 2)
