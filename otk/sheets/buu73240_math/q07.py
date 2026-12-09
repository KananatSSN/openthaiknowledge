"""ข้อ 7 — Σ1/((n + 1)(ln(n + 1))^p) (p = 1): by the integral test ∫dx/((x + 1)ln(x + 1)) = ln ln(x + 1) → ∞, ลู่ออก
(converges iff p > 1).

The answer is the verdict. ``check`` measures the growth of the integral of the terms (``_verdict``).
"""

import math

from ._verdict import series

PARAMS = {"p": 1.0}
ANSWER = "diverges"
VARIANTS = [{"p": 2.0}, {"p": 1.5}, {"p": 0.5}]


def solve(p=1.0):
    return "converges" if p > 1 else "diverges"


def check(p=1.0):
    return series(lambda x: 1 / ((x + 1) * math.log(x + 1) ** p))
