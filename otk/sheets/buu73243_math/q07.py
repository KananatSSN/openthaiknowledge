"""ข้อ 7 — Σ(2 + sin n)/n^p (p = 3): 1/n^p ≤ aₙ ≤ 3/n^p, and Σ3/n³ converges: ลู่เข้า by comparison (for p ≤ 1 the lower bound
diverges).

The answer is the verdict. ``check`` judges both bounds by the growth of their integrals (buu73240 ``_verdict``) and reports
the verdict they agree on.
"""

from otk.sheets.buu73240_math._verdict import by_growth

PARAMS = {"p": 3.0}
ANSWER = "converges"
VARIANTS = [{"p": 1.0}, {"p": 2.0}, {"p": 0.5}]


def solve(p=3.0):
    return "converges" if p > 1 else "diverges"


def check(p=3.0):
    lower = by_growth(lambda x: 1 / x ** p)
    upper = by_growth(lambda x: 3 / x ** p)
    if upper == "converges":
        return "converges"
    return "diverges" if lower == "diverges" else None
