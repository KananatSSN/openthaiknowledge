"""ข้อ 12 — AB ∥ DC gives y = 180 − 125 = 55; EF ∥ DC gives ∠FEG = 55 and z = 180 − 65 − 55 = 60; BE ∥ CG gives x = ∠EHC = 180 − 65
= 115. x − y + 2z = 180.

The answer is x − y + 2z. The angles' positions are read from the figure as the transcript describes it. ``check`` builds the figure
in coordinates."""

PARAMS = {'adh': 125.0, 'efg': 65.0}
ANSWER = 180.0
VARIANTS = [{'adh': 120.0}, {'efg': 70.0}, {'adh': 130.0, 'efg': 60.0}]
TOL = 1e-6
NOTE = "The figure is rebuilt from the transcript's description of it."


def solve(adh=125.0, efg=65.0):
    y = 180 - adh
    z = 180 - efg - (180 - adh)
    x = 180 - efg
    return x - y + 2 * z


def check(adh=125.0, efg=65.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))
    def meet(P, d, Q, e):
        den = d[0] * e[1] - d[1] * e[0]
        t = ((Q[0] - P[0]) * e[1] - (Q[1] - P[1]) * e[0]) / den
        return (P[0] + t * d[0], P[1] + t * d[1])
    D = (0.0, 0.0)
    up = (math.cos(math.radians(adh)), math.sin(math.radians(adh)))       # D → A
    A = (3 * up[0], 3 * up[1])
    E = (-2 * up[0], -2 * up[1])
    G = (-4 * up[0], -4 * up[1])
    # F on the horizontal through E with ∠EFG = efg; the line FG is CG, parallel to BE
    dirFG = (math.cos(math.radians(180 + efg)), math.sin(math.radians(180 + efg)))
    Fp = meet(E, (1.0, 0.0), G, dirFG)
    assert Fp[0] > E[0] and abs(ang(Fp, E, G) - efg) < 1e-6
    B = meet(A, (1.0, 0.0), E, dirFG)                                    # BE parallel to CG
    H = meet(B, (E[0] - B[0], E[1] - B[1]), D, (1.0, 0.0))
    C = meet(G, dirFG, D, (1.0, 0.0))
    y = ang(A, B, D)
    x = ang(H, E, C)
    z = ang(G, E, Fp)
    return x - y + 2 * z
