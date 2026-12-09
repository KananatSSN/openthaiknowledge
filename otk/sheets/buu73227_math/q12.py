"""ข้อ 12 — lim_{x→−1}(√(x⁴ + 3x²) + 2x)/(x + 1): 0/0; rationalize: (x⁴ + 3x² − 4x²)/((x + 1)(√(x⁴ + 3x²) − 2x))
= x²(x − 1)(x + 1)/((x + 1)(…)) → 1·(−2)/(2 + 2) = −1/2.

The answer is −1/2. ``check`` evaluates around −1 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 3.0}
ANSWER = -0.5
VARIANTS = [{"k": 8.0}, {"k": 0.0}, {"k": 15.0}]
TOL = 1e-8


def solve(k=3.0):
    """With √(x⁴ + k x²) + c x, c = √(1 + k) so the numerator vanishes at −1: N′(−1) = −(4 + 2k)/(2c) + c."""
    c = math.sqrt(1 + k)
    return -(4 + 2 * k) / (2 * c) + c


def check(k=3.0):
    c = math.sqrt(1 + k)
    return near(lambda x: (math.sqrt(x ** 4 + k * x * x) + c * x) / (x + 1), -1.0)
