"""ข้อ 7 — lim_{x→5⁺}(b − x)/((x − 5)(x − 3)) (b = 2): the numerator → b − 5 = −3 < 0 and the denominator → 0⁺, so −∞.

The answer is "-inf". ``check`` evaluates just right of 5 (buu73212 ``_lim``).
"""

from otk.sheets.buu73212_math._lim import blowup

PARAMS = {"b": 2.0}
ANSWER = "-inf"
VARIANTS = [{"b": 8.0}, {"b": 0.0}, {"b": 6.0}]


def solve(b=2.0):
    return "-inf" if b - 5 < 0 else "inf"


def check(b=2.0):
    return blowup(lambda x: (b - x) / ((x - 5) * (x - 3)), 5.0, 1)
