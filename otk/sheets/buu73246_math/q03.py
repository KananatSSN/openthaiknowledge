"""ข้อ 3 — Σ 9n/(e^{−n} + n): the terms tend to 9 ≠ 0, so ลู่ออก by the divergence test.

The answer is ("diverges", "divergence", 9). ``check`` evaluates a term far out (``_conv``).
"""

import math

from ._conv import far

PARAMS = {"k": 9.0}
ANSWER = ("diverges", "divergence", 9.0)
VARIANTS = [{"k": 1.0}, {"k": 0.5}, {"k": -4.0}]
TOL = 1e-5


def solve(k=9.0):
    return ("diverges", "divergence", k)


def check(k=9.0):
    lim = far(lambda n: k * n / (math.exp(-n) + n))
    return ("diverges" if abs(lim) > 1e-3 else "inconclusive", "divergence", lim)
