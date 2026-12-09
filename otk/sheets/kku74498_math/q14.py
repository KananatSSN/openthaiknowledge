"""ข้อ 14 — CG bisects ∠BCE and CF bisects ∠ECD (from the two congruences), so ∠GCF = ½ · 90° = 45°.

The answer is ∠GCF. ``t`` is AG as a fraction of the side. ``solve`` halves the right angle; ``check`` folds in coordinates and measures.
"""

import math

PARAMS = {"t": 0.4}
ANSWER = 45.0
VARIANTS = [{"t": 0.25}, {"t": 0.6}, {"t": 0.5}]
TOL = 1e-9


def solve(t=0.4):
    return 90 / 2


def check(t=0.4):
    B, C = (1.0, 1.0), (1.0, 0.0)
    G = (t, 1.0)
    gx, gy = C[0] - G[0], C[1] - G[1]
    k = ((B[0] - G[0]) * gx + (B[1] - G[1]) * gy) / (gx * gx + gy * gy)
    foot = (G[0] + k * gx, G[1] + k * gy)
    E = (2 * foot[0] - B[0], 2 * foot[1] - B[1])
    s = (0.0 - G[0]) / (E[0] - G[0])
    Fp = (0.0, G[1] + s * (E[1] - G[1]))
    u, v = (G[0] - C[0], G[1] - C[1]), (Fp[0] - C[0], Fp[1] - C[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
