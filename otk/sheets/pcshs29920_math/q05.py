"""ข้อ 1.5 — EB = EF and ∠BEF = 70° give ∠BFE = 55°, which equals ∠CBF (alternate angles); ∠DEG = 110° in the isosceles DEG gives
∠EDG = 35°: the difference is 20°.

The answer is ∠CBF − ∠EDG. ``check`` places the points in coordinates."""

PARAMS = {'bef': 70.0}
ANSWER = 20.0
VARIANTS = [{'bef': 60.0}, {'bef': 80.0}, {'bef': 50.0}]
TOL = 1e-9


def solve(bef=70.0):
    return (180 - bef) / 2 - bef / 2


def check(bef=70.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    E = (0.0, 0.0)
    F = (10.0, 0.0)
    B = (10 * math.cos(math.radians(bef)), 10 * math.sin(math.radians(bef)))
    C = (B[0] + 5.0, B[1])
    D = (-4.0, 0.0)
    G = (4 * math.cos(math.radians(bef)), 4 * math.sin(math.radians(bef)))
    return ang(B, C, F) - ang(D, E, G)
