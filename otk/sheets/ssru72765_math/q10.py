"""ข้อ 8 — Σ 1/aᵏ = 1/(a − 1) and Σ (1/(kaᵏ) − 1/((k + 1)aᵏ⁺¹)) = 1/a (|a| > 1), so 1/(a − 1) + 1/a = V (V = 1/132):
a² − (1 + 2/V)a + 1/V = 0, a = (265 + √69697)/2 (the other root is below 1).

The answer is a. ``solve`` takes the root above 1; ``check`` bisects on the numeric partial sums (3000 terms) over (1.5, 10⁵).
"""

import math

PARAMS = {"V": 1 / 132}
ANSWER = (265 + math.sqrt(69697)) / 2
VARIANTS = [{"V": 0.5}, {"V": 1.0}, {"V": 0.01}]
TOL = 1e-6


def solve(V=1 / 132):
    b = 1 + 2 / V
    return (b + math.sqrt(b * b - 4 / V)) / 2


def check(V=1 / 132):
    def S(a):
        q = 1 / a
        return sum(q ** k * (1 - 1 / ((k + 1) * a) + 1 / k) for k in range(1, 3001))

    lo, hi = 1.5, 1e5
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if S(mid) > V else (lo, mid)
    return (lo + hi) / 2
