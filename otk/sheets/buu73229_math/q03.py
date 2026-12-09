"""ข้อ 3 — lim_{x→1⁻}(x² − c x)/(x − 1) (c = 2): the numerator → 1 − c = −1 < 0 and the denominator → 0⁻, so +∞.

The answer is "inf". ``check`` evaluates just left of 1 (buu73212 ``_lim``).
"""

from otk.sheets.buu73212_math._lim import blowup

PARAMS = {"c": 2.0}
ANSWER = "inf"
VARIANTS = [{"c": 0.0}, {"c": 5.0}, {"c": -1.0}]


def solve(c=2.0):
    return "inf" if 1 - c < 0 else "-inf"


def check(c=2.0):
    return blowup(lambda x: (x * x - c * x) / (x - 1), 1.0, -1)
