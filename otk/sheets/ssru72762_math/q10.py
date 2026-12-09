"""ข้อ 8 — Σ (a/(a + 1))ᵏ = a (geometric, ratio < 1 for a > −1/2) and Σ (k/aᵏ − (k + 1)/aᵏ⁺¹) = 1/a (telescoping, |a| > 1), so a + 1/a = V
(V = 5/2): a = 2 (the root 1/2 fails |a| > 1).

The answer is a. ``solve`` takes the root of a² − Va + 1 above 1; ``check`` bisects on the numeric partial sums (2000 terms) over (1, 20).
"""

import math

PARAMS = {"V": 2.5}
ANSWER = 2.0
VARIANTS = [{"V": 10 / 3}, {"V": 4.25}, {"V": 2.05}]
TOL = 1e-6


def solve(V=2.5):
    return (V + math.sqrt(V * V - 4)) / 2


def check(V=2.5):
    def S(a):
        r, q = a / (a + 1), 1 / a
        return sum(r ** k + k * q ** k - (k + 1) * q ** (k + 1) for k in range(1, 2001))

    lo, hi = 1.0 + 1e-9, 20.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if S(mid) < V else (lo, mid)
    return (lo + hi) / 2
