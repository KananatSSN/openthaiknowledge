"""ข้อ 10 — Σ (−1)ᵏ ln(1 + 1/kᵖ) (p = 2): ln(1 + 1/k²) ≤ 1/k², so it converges absolutely — NOT conditionally convergent. (For 0 < p ≤ 1 it
would be conditionally convergent; for p ≤ 0 divergent.)

The answer is the classification. ``solve`` decides by p; ``check`` looks at the terms, the tail of Σ|terms| between 10⁴ and 10⁵,
and the alternating partial sums (averaged over consecutive N) at 10⁴ and 10⁵.
"""

import math

PARAMS = {"p": 2.0}
ANSWER = "absolutely convergent"
VARIANTS = [{"p": 1.0}, {"p": 0.5}, {"p": 0.0}]
NOTE = "Recorded as 'absolutely convergent', i.e. not conditionally convergent."


def solve(p=2.0):
    if p <= 0:
        return "divergent"
    return "absolutely convergent" if p > 1 else "conditionally convergent"


def check(p=2.0):
    def t(k):
        return math.log1p(k ** -p)

    if t(10 ** 6) > 0.1:
        return "divergent"
    if sum(t(k) for k in range(10 ** 4, 10 ** 5)) < 0.01:
        return "absolutely convergent"
    s, avg = 0.0, {}
    for k in range(1, 10 ** 5 + 2):
        s += (-1) ** k * t(k)
        if k in (10 ** 4, 10 ** 4 + 1, 10 ** 5, 10 ** 5 + 1):
            avg[k] = s
    a1 = (avg[10 ** 4] + avg[10 ** 4 + 1]) / 2
    a2 = (avg[10 ** 5] + avg[10 ** 5 + 1]) / 2
    return "conditionally convergent" if abs(a1 - a2) < 1e-3 else "divergent"
