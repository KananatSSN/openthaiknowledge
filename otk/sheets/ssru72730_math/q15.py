"""ข้อ 3.3 (digest 15) — Σ1/(n + 1)^p (p = 1/2): a p-series with p ≤ 1, diverges.

The answer is the verdict. ``check`` measures the growth of the integral of the terms (buu73240 ``_verdict``).
"""

from otk.sheets.buu73240_math._verdict import series

PARAMS = {"p": 0.5}
ANSWER = "diverges"
VARIANTS = [{"p": 2.0}, {"p": 1.0}, {"p": 1.5}]


def solve(p=0.5):
    return "converges" if p > 1 else "diverges"


def check(p=0.5):
    return series(lambda x: 1 / (x + 1) ** p, far=1e18)
