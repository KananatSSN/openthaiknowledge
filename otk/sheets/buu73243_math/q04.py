"""ข้อ 4 — Σ2/e^{−kn} = Σ2e^{kn} (k = 3): the terms grow without bound, ลู่ออก by the divergence test (k < 0: geometric, converges).

The answer is the verdict. ``check`` looks at the term at n = 1000 through logarithms, then at the ratio of terms.
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"k": 3.0}
ANSWER = "diverges"
VARIANTS = [{"k": -1.0}, {"k": 0.0}, {"k": -0.5}]


def solve(k=3.0):
    return "converges" if k < 0 else "diverges"


def check(k=3.0):
    def log_term(n):
        return math.log(2) + k * n

    if log_term(1000) > -13.8:
        return "diverges"
    return "converges" if ratio(log_term) < 0.99 else "diverges"
