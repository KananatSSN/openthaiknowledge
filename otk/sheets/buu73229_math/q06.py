"""ข้อ 6 — lim_{x→1}(2 − √(3x + 1))/(√(x + 8) − 3): rationalize both: (3 − 3x)(√(x + 8) + 3)/((x − 1)(2 + √(3x + 1))) → −3·6/4 = −9/2.

The answer is −9/2. ``check`` evaluates around 1 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 3.0}
ANSWER = -4.5
VARIANTS = [{"k": 8.0}, {"k": 1.0}, {"k": 15.0}]
TOL = 1e-8


def solve(k=3.0):
    """With √(k x + 4 − k) on top (still 2 at x = 1): −(k/4)/(1/6) = −3k/2."""
    return -1.5 * k


def check(k=3.0):
    return near(lambda x: (2 - math.sqrt(k * x + 4 - k)) / (math.sqrt(x + 8) - 3), 1.0)
