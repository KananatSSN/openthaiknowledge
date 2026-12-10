"""ข้อ 5 — lim_{x→2}(3 − √(5x − 1))/(x² + 2x − 8): rationalize: 5(2 − x)/((3 + √(5x − 1))(x − 2)(x + 4)) → −5/(6·6) = −5/36.

The answer is −5/36. Variants put k in place of 5 (√(kx + 9 − 2k), still 3 at x = 2). ``check`` evaluates around 2 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 5.0}
ANSWER = -5 / 36
VARIANTS = [{"k": 1.5}, {"k": 3.0}, {"k": 10.0}]
TOL = 1e-8


def solve(k=5.0):
    """With √(k x + 9 − 2k) (so the root is 3 at x = 2): −k/((3 + 3)·6)."""
    return -k / 36


def check(k=5.0):
    return near(lambda x: (3 - math.sqrt(k * x + 9 - 2 * k)) / (x * x + 2 * x - 8), 2.0)
