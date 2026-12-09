"""ข้อ 4 — ∠BCD = 165° puts BC 15° below the horizontal; EF is vertical, so ∠BGF = 90 − 15 = 75°.

The answer is ∠BGF. ``check`` places the points in coordinates."""

PARAMS = {'bcd': 165.0}
ANSWER = 75.0
VARIANTS = [{'bcd': 150.0}, {'bcd': 120.0}, {'bcd': 135.0}]
TOL = 1e-9


def solve(bcd=165.0):
    return bcd - 90


def check(bcd=165.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    th = math.radians(180 - bcd)
    B = (0.0, 0.0)
    C = (10 * math.cos(th), -10 * math.sin(th))
    D = (C[0] + 5, C[1])
    G = (C[0] / 2, C[1] / 2)
    Fp = (G[0], G[1] + 3)
    assert abs(ang(C, B, D) - bcd) < 1e-9
    return ang(G, B, Fp)
