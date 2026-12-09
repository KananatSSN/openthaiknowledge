"""ข้อ 5 — lim_{x→1−c²}(x − 1 + c²)/(c − √(1 − x)) (c = 2, the point x = −3): multiply by the conjugate:
(c + √(1 − x)) → 2c = 4.

The answer is 2c = 4. ``check`` evaluates around the point (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"c": 2.0}
ANSWER = 4.0
VARIANTS = [{"c": 3.0}, {"c": 1.5}, {"c": 5.0}]
TOL = 1e-8


def solve(c=2.0):
    return 2 * c


def check(c=2.0):
    x0 = 1 - c * c
    return near(lambda x: (x - x0) / (c - math.sqrt(1 - x)), x0)
