"""ข้อ 11 — lim_{x→2}(x² + 5x − 14)/(3x² − 4x − 4) = lim (x + 7)/(3x + 2) = 9/8.

The answer is 9/8. ``check`` evaluates around 2 (buu73217 ``_num.near``).
"""

from otk.sheets.buu73217_math._num import near

PARAMS = {"c": 7.0}
ANSWER = 9 / 8
VARIANTS = [{"c": 1.0}, {"c": -3.0}, {"c": 10.0}]
TOL = 1e-8


def solve(c=7.0):
    """Numerator (x − 2)(x + c) = x² + (c − 2)x − 2c."""
    return (2 + c) / 8


def check(c=7.0):
    return near(lambda x: (x * x + (c - 2) * x - 2 * c) / (3 * x * x - 4 * x - 4), 2.0)
