"""ข้อ 3 — xᵖ ≤ x for x ≥ 1 (p = 1/2): h = x − xᵖ has h(1) = 0 and h′ = 1 − pxᵖ⁻¹ ≥ 1 − p > 0, so by the MVT h ≥ 0 (for p > 1, h → −∞).

A proof item; the answer records inf h on [1, ∞) (0, or "-inf" for p > 1). ``check`` scans [1, 1000].
"""

PARAMS = {"p": 0.5}
ANSWER = 0.0
VARIANTS = [{"p": 0.25}, {"p": 1.0}, {"p": 1.5}]
TOL = 1e-9
NOTE = "A proof; recorded as the least value of x − xᵖ on x ≥ 1 (0, so the inequality holds)."


def solve(p=0.5):
    return 0.0 if p <= 1 else "-inf"


def check(p=0.5):
    m = min((1 + i / 100) - (1 + i / 100) ** p for i in range(99901))
    return "-inf" if m < -100 else m
