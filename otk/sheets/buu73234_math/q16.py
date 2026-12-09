"""ข้อ 16 — lim_{x→0}(sin x − x)/(eˣ − x − 1): numerator ≈ −x³/6, denominator ≈ x²/2, so the quotient ≈ −x/3 → 0.

The answer is 0. ``check`` evaluates around 0 (buu73217 ``_num.near``).
"""

import math

from otk.sheets.buu73217_math._num import near

PARAMS = {"k": 1.0}
ANSWER = 0.0
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
TOL = 1e-6


def solve(k=1.0):
    """With sin(kx) − kx on top the numerator is still O(x³), so the limit stays 0."""
    return 0.0


def check(k=1.0):
    return near(lambda x: (math.sin(k * x) - k * x) / (math.expm1(x) - x), 0.0)
