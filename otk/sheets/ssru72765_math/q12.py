"""ข้อ 10 — Σ (−1)ᵏ (k + 1)/(kʳ + 1) (r = 2): the terms decrease to 0 (Leibniz) but (k + 1)/(k² + 1) ≥ 1/k, so Σ|terms| diverges:
conditionally convergent. (r > 2: absolutely; r ≤ 1: divergent.)

A proof item; the answer records the classification. ``solve`` decides by r; ``check`` looks at the terms, the tail of Σ|terms|
between 10⁴ and 10⁵, and the averaged alternating partial sums at 10⁴ and 10⁵.
"""

PARAMS = {"r": 2.0}
ANSWER = "conditionally convergent"
VARIANTS = [{"r": 3.0}, {"r": 1.5}, {"r": 1.0}]
NOTE = "A proof; recorded as the classification."


def solve(r=2.0):
    if r <= 1:
        return "divergent"
    return "absolutely convergent" if r > 2 else "conditionally convergent"


def check(r=2.0):
    def t(k):
        return (k + 1) / (k ** r + 1)

    if t(10 ** 6) > 0.1:
        return "divergent"
    if sum(t(k) for k in range(10 ** 4, 10 ** 5)) < 0.01:
        return "absolutely convergent"
    s, part = 0.0, {}
    for k in range(1, 10 ** 5 + 2):
        s += (-1) ** k * t(k)
        part[k] = s
    a1 = (part[10 ** 4] + part[10 ** 4 + 1]) / 2
    a2 = (part[10 ** 5] + part[10 ** 5 + 1]) / 2
    return "conditionally convergent" if abs(a1 - a2) < 1e-3 else "divergent"
