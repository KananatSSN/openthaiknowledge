"""ข้อ 17 — Σ k√(n⁵ + 2)/(n³ + 2n − 1) (k = 5): against Σ 1/√n, √n·aₙ → k > 0, and Σ 1/√n diverges (p = 1/2), so ลู่ออก by
limit comparison.

The answer is ("diverges", "limit comparison", k). ``check`` evaluates √n·aₙ far out.
"""

import math

PARAMS = {"k": 5.0}
ANSWER = ("diverges", "limit comparison", 5.0)
VARIANTS = [{"k": 1.0}, {"k": 0.5}, {"k": 12.0}]
TOL = 1e-6


def solve(k=5.0):
    return ("diverges", "limit comparison", k)


def check(k=5.0):
    n = 1e8
    lim = math.sqrt(n) * k * math.sqrt(n ** 5 + 2) / (n ** 3 + 2 * n - 1)
    return ("diverges" if lim > 1e-6 else "inconclusive", "limit comparison", lim)
