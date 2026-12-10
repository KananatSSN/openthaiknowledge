"""ข้อ 6 — lim_{x→0}(1 − √(kx + 1))/x (k = 1): multiply by the conjugate: −k/(1 + √(kx + 1)) → −k/2 = −1/2.

The answer is −k/2. ``check`` evaluates around 0 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 1.0}
ANSWER = -0.5
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 4.0}]
TOL = 1e-8


def solve(k=1.0):
    return -k / 2


def check(k=1.0):
    return near(lambda x: (1 - math.sqrt(k * x + 1)) / x, 0.0)
