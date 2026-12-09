"""ข้อ 8 — Σ(c + 1/eⁿ) (c = 2): the terms tend to c ≠ 0, so ลู่ออก by the divergence test (for c = 0 it is geometric and converges).

The answer is the verdict. ``check`` evaluates the terms at n = 10⁹, then the ratio of terms.
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"c": 2.0}
ANSWER = "diverges"
VARIANTS = [{"c": 0.0}, {"c": 1.0}, {"c": -1.0}]


def solve(c=2.0):
    return "diverges" if c else "converges"


def check(c=2.0):
    if abs(c + math.exp(-1000.0)) > 1e-6:                  # the term at n = 1000 and beyond
        return "diverges"
    return "converges" if ratio(lambda n: math.log(abs(c + math.exp(-n))) if c else -n) < 0.99 else "diverges"
