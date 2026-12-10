"""ข้อ 7 — Σ (2^{n−1}/(2ⁿ − 1))ⁿ: the nth root 2^{n−1}/(2ⁿ − 1) → 1/2 < 1, so ลู่เข้า by the root test.

The answer is ("converges", "root", 1/2). ``check`` evaluates the nth root far out from ln aₙ (``_conv``).
"""

import math

from ._conv import root

PARAMS = {"b": 2.0}
ANSWER = ("converges", "root", 0.5)
VARIANTS = [{"b": 3.0}, {"b": 5.0}, {"b": 1.5}]
TOL = 1e-6


def solve(b=2.0):
    return ("converges", "root", 1 / b)


def check(b=2.0):
    # ln aₙ = n[(n − 1)ln b − ln(bⁿ − 1)] = n[−ln b − ln(1 − b⁻ⁿ)]
    r = root(lambda n: n * (-math.log(b) - math.log1p(-(b ** -n))))
    return ("converges" if r < 1 else "diverges", "root", r)
