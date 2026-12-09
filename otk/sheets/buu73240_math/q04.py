"""ข้อ 4 — Σ b^{n+1}/(2n)! (b = 3): by the ratio test a_{n+1}/aₙ = b/((2n + 1)(2n + 2)) → 0 < 1, ลู่เข้า.

The answer is the verdict. ``check`` evaluates the ratio at n = 10⁸ from logarithms (buu73246 ``_conv.ratio``).
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"b": 3.0}
ANSWER = "converges"
VARIANTS = [{"b": 10.0}, {"b": 100.0}, {"b": 0.5}]


def solve(b=3.0):
    return "converges"


def check(b=3.0):
    r = ratio(lambda n: (n + 1) * math.log(b) - math.lgamma(2 * n + 1))
    return "converges" if r < 0.99 else "diverges"
