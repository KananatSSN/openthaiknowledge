"""ข้อ 16 — Σ (2n + 3)!(−1)ⁿ/bⁿ (b = 5): |a_{n+1}/aₙ| = (2n + 5)(2n + 4)/b → ∞, so ลู่ออก by the ratio test.

The answer is ("diverges", "ratio"). ``check`` evaluates the ratio far out from ln|aₙ| (buu73246 ``_conv``).
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"b": 5.0}
ANSWER = ("diverges", "ratio")
VARIANTS = [{"b": 100.0}, {"b": 2.0}, {"b": 1000.0}]


def solve(b=5.0):
    return ("diverges", "ratio")


def check(b=5.0):
    r = ratio(lambda n: math.lgamma(2 * n + 4) - n * math.log(b), 10 ** 4)
    return ("diverges" if r > 1 else "converges", "ratio")
