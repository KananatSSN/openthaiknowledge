"""ข้อ 9 — lim_{x→−2⁺}(x² + c)/(x² − x − 6) (c = 1): the denominator (x − 3)(x + 2) → 0⁻ from the right (x − 3 < 0, x + 2 > 0)
and the numerator → 4 + c > 0, so −∞.

The answer is "-inf". ``check`` evaluates just right of −2 (buu73212 ``_lim``).
"""

from otk.sheets.buu73212_math._lim import blowup

PARAMS = {"c": 1.0}
ANSWER = "-inf"
VARIANTS = [{"c": -10.0}, {"c": 0.0}, {"c": 5.0}]


def solve(c=1.0):
    return "-inf" if 4 + c > 0 else "inf"


def check(c=1.0):
    return blowup(lambda x: (x * x + c) / (x * x - x - 6), -2.0, 1)
