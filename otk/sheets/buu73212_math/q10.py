"""ข้อ 10 — lim_{x→1}(x² − 3x + 2)/(k x − √((k² − 1)x + 1)) (k = 2): 0/0; by L'Hôpital the numerator's derivative is −1 and the
denominator's is k − (k² − 1)/(2k) = (k² + 1)/(2k) = 5/4, so the limit is −2k/(k² + 1) = −4/5.

The answer is −4/5. ``check`` evaluates around x = 1 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 2.0}
ANSWER = -0.8
VARIANTS = [{"k": 3.0}, {"k": 1.5}, {"k": 5.0}]
TOL = 1e-8


def solve(k=2.0):
    return -2 * k / (k * k + 1)


def check(k=2.0):
    return near(lambda x: (x * x - 3 * x + 2) / (k * x - math.sqrt((k * k - 1) * x + 1)), 1.0)
