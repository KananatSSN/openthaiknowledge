"""ข้อ 14 — lim_{x→−1⁺}(c + √(1 − x²))/(x + 1) (c = −1): the numerator → c = −1 < 0, the denominator → 0⁺, so −∞.

The answer is "-inf". ``check`` evaluates just right of −1 (buu73212 ``_lim``).
"""

import math

from otk.sheets.buu73212_math._lim import blowup

PARAMS = {"c": -1.0}
ANSWER = "-inf"
VARIANTS = [{"c": 1.0}, {"c": -3.0}, {"c": 0.5}]


def solve(c=-1.0):
    return "-inf" if c < 0 else "inf"


def check(c=-1.0):
    return blowup(lambda x: (c + math.sqrt(1 - x * x)) / (x + 1), -1.0, 1)
