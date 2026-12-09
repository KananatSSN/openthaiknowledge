"""ข้อ 10 — Σ(−1)^{n+1}·3/(n√n): Σ3/n^{3/2} converges (p-series, p = 3/2 > 1), so ลู่เข้าอย่างสัมบูรณ์.

The answer is "absolute", "conditional" or "diverges" (``_alt``), with p the power of n.
"""

from ._alt import verdict, verdict_numeric

PARAMS = {"p": 1.5}
ANSWER = "absolute"
VARIANTS = [{"p": 1.0}, {"p": 0.5}, {"p": 3.0}]


def solve(p=1.5):
    return verdict(p)


def check(p=1.5):
    return verdict_numeric(lambda x: 3 / x ** p)
