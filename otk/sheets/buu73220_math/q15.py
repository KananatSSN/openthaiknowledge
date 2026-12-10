"""ข้อ 15 — Σ (−1)ⁿ ln(kn/(n − 1)) (k = 2): the terms tend to ±ln k ≠ 0, so ลู่ออก by the divergence (nth-term) test.

The answer is ("diverges", "divergence", ln k). ``check`` evaluates a far term (buu73246 ``_conv``).
"""

import math

from otk.sheets.buu73246_math._conv import far

PARAMS = {"k": 2.0}
ANSWER = ("diverges", "divergence", math.log(2))
VARIANTS = [{"k": 3.0}, {"k": 1.5}, {"k": 10.0}]
TOL = 1e-6


def solve(k=2.0):
    return ("diverges", "divergence", math.log(k))


def check(k=2.0):
    lim = abs(far(lambda n: (-1) ** n * math.log(k * n / (n - 1))))
    return ("diverges" if lim > 1e-3 else "inconclusive", "divergence", lim)
