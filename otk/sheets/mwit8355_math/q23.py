"""ข้อ 23 — (−0.8, a) and (1.6, b) with b − a = 3.2: Δx = 2.4, Δy = 3.2, so d_E = 4, d_T = 5.6 and 4d_E + 5d_T = 44.

The answer is 4d_E + 5d_T. ``check`` puts a = 0 and measures.
"""

import math

PARAMS = {"x": (-0.8, 1.6), "dy": 3.2}
ANSWER = 44.0
VARIANTS = [{"dy": 1.8}, {"x": (0.0, 3.0), "dy": 4.0}, {"x": (1.0, -1.0)}]
TOL = 1e-9


def solve(x=(-0.8, 1.6), dy=3.2):
    dx = abs(x[1] - x[0])
    return 4 * math.hypot(dx, dy) + 5 * (dx + abs(dy))


def check(x=(-0.8, 1.6), dy=3.2):
    A, B = (x[0], 7.0), (x[1], 7.0 + dy)
    return 4 * math.dist(A, B) + 5 * sum(abs(p - q) for p, q in zip(A, B))
