"""ข้อ 9 — Σ(−1)^{n+1}·2/(3n + 6): the terms decrease to 0, so it converges (alternating series test), but Σ2/(3n + 6)
diverges like the harmonic series: ลู่เข้าอย่างมีเงื่อนไข.

The answer is "absolute", "conditional" or "diverges" (``_alt``), with p the power of (3n + 6).
"""

from ._alt import verdict, verdict_numeric

PARAMS = {"p": 1.0}
ANSWER = "conditional"
VARIANTS = [{"p": 2.0}, {"p": 0.5}, {"p": 0.0}]


def solve(p=1.0):
    return verdict(p)


def check(p=1.0):
    return verdict_numeric(lambda x: 2 / (3 * x + 6) ** p)
