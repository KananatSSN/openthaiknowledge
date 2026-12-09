"""ข้อ 9 — Σ_{n≥2} 2/(n(ln n)^p) (p = 4): ∫2dx/(x(ln x)^p) = −2/((p − 1)(ln x)^{p−1}) is bounded, ลู่เข้า by the integral test (iff p > 1).

The answer is the verdict. ``check`` measures the growth of the integral of the terms (buu73240 ``_verdict``; shifted by one so
the logarithm stays away from 0 near the start).
"""

import math

from otk.sheets.buu73240_math._verdict import series

PARAMS = {"p": 4.0}
ANSWER = "converges"
VARIANTS = [{"p": 1.0}, {"p": 2.0}, {"p": 0.5}]


def solve(p=4.0):
    return "converges" if p > 1 else "diverges"


def check(p=4.0):
    return series(lambda x: 2 / ((x + 1) * math.log(x + 1) ** p))
