"""ข้อ 13 — ∫_C xz ds, C the segment (1, 2, 3) → (3, −2, 7): r(t) = (1 + 2t, 2 − 4t, 3 + 4t), |r′| = 6:
6∫₀¹(1 + 2t)(3 + 4t)dt = 6(3 + 5 + 8/3) = 64.

The answer is 64. ``solve`` integrates the quadratic exactly; ``check`` sums xz over a fine midpoint partition of the segment by
arc length.
"""

import math

PARAMS = {"Q": (3.0, -2.0, 7.0)}
P = (1.0, 2.0, 3.0)
ANSWER = 64.0
VARIANTS = [{"Q": (1.0, 2.0, 5.0)}, {"Q": (0.0, 0.0, 0.0)}, {"Q": (4.0, 1.0, -1.0)}]
TOL = 1e-6


def solve(Q=(3.0, -2.0, 7.0)):
    L = math.dist(P, Q)
    ax, bx = P[0], Q[0] - P[0]
    az, bz = P[2], Q[2] - P[2]
    return L * (ax * az + (ax * bz + bx * az) / 2 + bx * bz / 3)


def check(Q=(3.0, -2.0, 7.0)):
    n = 20000
    L = math.dist(P, Q)
    total = 0.0
    for i in range(n):
        t = (i + 0.5) / n
        x = P[0] + t * (Q[0] - P[0])
        z = P[2] + t * (Q[2] - P[2])
        total += x * z * L / n
    return total
