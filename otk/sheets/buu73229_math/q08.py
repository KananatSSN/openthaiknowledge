"""ข้อ 8 — lim_{x→0} x²/sin²(kx) (k = 2) = (1/k²)·lim (kx/sin kx)² = 1/4.

The answer is 1/k². ``check`` evaluates around 0 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 2.0}
ANSWER = 0.25
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=2.0):
    return 1 / (k * k)


def check(k=2.0):
    return near(lambda x: x * x / math.sin(k * x) ** 2, 0.0)
