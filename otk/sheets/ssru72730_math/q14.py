"""ข้อ 3.2 (digest 14) — Σ arctan n/(n^p + 1) (p = 2): 0 ≤ arctan n/(n² + 1) ≤ (π/2)/(n² + 1), and Σ1/(n² + 1) converges: converges
by comparison (for p ≤ 1 the terms behave like (π/2)/n^p and it diverges).

The answer is the verdict. ``check`` judges the comparison bounds by integral growth (buu73240 ``_verdict``): the upper bound
(π/2)/(x^p + 1) and the lower bound (π/4)/(x^p + 1) (arctan n ≥ π/4 for n ≥ 1).
"""

import math

from otk.sheets.buu73240_math._verdict import by_growth

PARAMS = {"p": 2.0}
ANSWER = "converges"
VARIANTS = [{"p": 1.0}, {"p": 3.0}, {"p": 0.5}]


def solve(p=2.0):
    return "converges" if p > 1 else "diverges"


def check(p=2.0):
    if by_growth(lambda x: math.pi / 2 / (x ** p + 1)) == "converges":
        return "converges"
    return "diverges" if by_growth(lambda x: math.pi / 4 / (x ** p + 1)) == "diverges" else None
