"""ข้อ 8 — Σn!/b^{n+1} (b = 3): a_{n+1}/aₙ = (n + 1)/b → ∞, ลู่ออก by the ratio test (for every b > 0).

The answer is the verdict. ``check`` evaluates the ratio at n = 10⁸ from logarithms (buu73246 ``_conv.ratio``).
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"b": 3.0}
ANSWER = "diverges"
VARIANTS = [{"b": 10.0}, {"b": 100.0}, {"b": 1.5}]


def solve(b=3.0):
    return "diverges"


def check(b=3.0):
    r = ratio(lambda n: math.lgamma(n + 1) - (n + 1) * math.log(b))
    return "converges" if r < 0.99 else "diverges"
