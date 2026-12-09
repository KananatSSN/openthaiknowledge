"""ข้อ 9 — Σ|aₖ| and Σ|bₖ| converge ⇒ Σ|aₖ + bₖ| converges (|aₖ + bₖ| ≤ |aₖ| + |bₖ|, so the Cauchy tails are bounded by the sum of the two).

A proof item; the answer records the verdict for aₖ = (−1)ᵏ/kᵖ and bₖ = 1/2ᵏ (p = 2). ``solve`` decides by p (p > 1: both absolutely
convergent); ``check`` measures the tail of Σ|aₖ + bₖ| between 10⁴ and 10⁵.
"""

PARAMS = {"p": 2.0}
ANSWER = "absolutely convergent"
VARIANTS = [{"p": 3.0}, {"p": 1.0}, {"p": 0.5}]
NOTE = "A proof; recorded as the verdict for one pair of absolutely convergent series (the variants with p ≤ 1 drop the hypothesis)."


def solve(p=2.0):
    return "absolutely convergent" if p > 1 else "not absolutely convergent"


def check(p=2.0):
    tail = sum(abs((-1) ** k / k ** p + 0.5 ** k) for k in range(10 ** 4, 10 ** 5))
    return "absolutely convergent" if tail < 0.01 else "not absolutely convergent"
