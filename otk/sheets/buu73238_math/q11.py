"""ข้อ 11 — C: r(t) = ⟨3 − 2t, 3t − 3, 1/√13⟩, 0 ≤ t ≤ T (T = 1): x + y = t, |r′| = √13, so ∫_C z cos(x + y)ds = ∫₀ᵀ cos t dt = sin T = sin 1.

The answer is sin T. ``check`` sums z cos(x + y) over a fine midpoint partition of the curve by arc length.
"""

import math

PARAMS = {"T": 1.0}
ANSWER = math.sin(1)
VARIANTS = [{"T": 2.0}, {"T": 0.5}, {"T": math.pi}]
TOL = 1e-8


def solve(T=1.0):
    return math.sin(T)


def check(T=1.0):
    def r(t):
        return (3 - 2 * t, 3 * t - 3, 1 / math.sqrt(13))

    n = 20000
    total = 0.0
    for i in range(n):
        a, b = r(T * i / n), r(T * (i + 1) / n)
        m = [(p + q) / 2 for p, q in zip(a, b)]
        total += m[2] * math.cos(m[0] + m[1]) * math.dist(a, b)
    return total
