"""ข้อ 6 — Σ (n + 1)!/(n²eⁿ): a_{n+1}/aₙ = (n + 2)n²/((n + 1)²e) → ∞, so ลู่ออก by the ratio test.

The answer is ("diverges", "ratio"). ``check`` evaluates the ratio far out from ln aₙ (``_conv``).
"""

import math

from ._conv import ratio

PARAMS = {"p": 2.0}
ANSWER = ("diverges", "ratio")
VARIANTS = [{"p": 1.0}, {"p": 3.0}, {"p": 5.0}]


def solve(p=2.0):
    return ("diverges", "ratio")


def check(p=2.0):
    r = ratio(lambda n: math.lgamma(n + 2) - p * math.log(n) - n)
    return ("diverges" if r > 1 else "converges", "ratio")
