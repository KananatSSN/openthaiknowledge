"""ข้อ 17 — Σ bⁿ/(n + 1)! (b = 2): a_{n+1}/aₙ = b/(n + 2) → 0 < 1, so ลู่เข้า by the ratio test.

The answer is ("converges", "ratio"). ``check`` evaluates the ratio far out from ln aₙ (buu73246 ``_conv``).
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"b": 2.0}
ANSWER = ("converges", "ratio")
VARIANTS = [{"b": 10.0}, {"b": 0.5}, {"b": 100.0}]


def solve(b=2.0):
    return ("converges", "ratio")


def check(b=2.0):
    r = ratio(lambda n: n * math.log(b) - math.lgamma(n + 2), 10 ** 4)
    return ("converges" if r < 1 else "diverges", "ratio")
