"""ข้อ 12 — ∫_C z ds on the segment (−2, 1, 0) → (0, −1, 1): length 3, z = t, so 3∫₀¹t dt = 3/2 (buu73233 ข้อ 13 pattern).

The answer is L·(z₀ + z₁)/2. ``check`` sums z over a fine midpoint partition.
"""

import math

PARAMS = {"Q": (0.0, -1.0, 1.0)}
P = (-2.0, 1.0, 0.0)
ANSWER = 1.5
VARIANTS = [{"Q": (1.0, 2.0, 5.0)}, {"Q": (0.0, 0.0, 0.0)}, {"Q": (4.0, 1.0, -1.0)}]
TOL = 1e-9


def solve(Q=(0.0, -1.0, 1.0)):
    return math.dist(P, Q) * (P[2] + Q[2]) / 2


def check(Q=(0.0, -1.0, 1.0)):
    n = 1000
    L = math.dist(P, Q)
    return sum((P[2] + (i + 0.5) / n * (Q[2] - P[2])) * L / n for i in range(n))
