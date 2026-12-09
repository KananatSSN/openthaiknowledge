"""ข้อ 3 — 1/x ≤ xᵖ for x ≥ 1 (p = 1/2): h(x) = xᵖ − 1/x has h(1) = 0 and, by the MVT, h(x) − h(1) = h′(ξ)(x − 1) ≥ 0 since
h′ = pxᵖ⁻¹ + x⁻² > 0 (for p > −1).

A proof item; the answer records min h on [1, ∞) (0, at x = 1). ``check`` takes the minimum over a grid on [1, 100].
"""

PARAMS = {"p": 0.5}
ANSWER = 0.0
VARIANTS = [{"p": 1.0}, {"p": 0.1}, {"p": -0.5}]
TOL = 1e-9
NOTE = "A proof; recorded as the least value of xᵖ − 1/x on x ≥ 1 (0, so the inequality holds)."


def solve(p=0.5):
    return 0.0 if p > -1 else None


def check(p=0.5):
    return min((1 + i / 100) ** p - 1 / (1 + i / 100) for i in range(9901))
