"""ข้อ 1.25 — the fold gives ∠BEF = 30° (from ∠BFE = 60°) and ∠AED = ∠DEP, so 2X + 30 = 180: X = 75°.

The answer is X. The figure is read as the transcript describes it. ``check`` folds a unit square in coordinates."""

PARAMS = {'bfe': 60.0}
ANSWER = 75.0
VARIANTS = [{'bfe': 50.0}, {'bfe': 70.0}, {'bfe': 45.0}]
TOL = 1e-4
NOTE = 'The folds meet when A and C land on the same point of EF.'


def solve(bfe=60.0):
    return (180 - (90 - bfe)) / 2


def check(bfe=60.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    # B = (1, 0); E on AB at (1 − t, 0), F on BC at (1, t·tan(90 − bfe))
    A, D = (0.0, 0.0), (0.0, 1.0)
    bef = 90 - bfe
    lo, hi = 0.01, 0.99
    def fold_ok(e):
        E = (e, 0.0)
        Fp = (1.0, (1 - e) * math.tan(math.radians(bef)))
        # reflect A over DE and C over DF; they should coincide
        def refl(P, Q1, Q2):
            dx, dy = Q2[0] - Q1[0], Q2[1] - Q1[1]
            t = ((P[0] - Q1[0]) * dx + (P[1] - Q1[1]) * dy) / (dx * dx + dy * dy)
            Fx, Fy = Q1[0] + t * dx, Q1[1] + t * dy
            return (2 * Fx - P[0], 2 * Fy - P[1])
        a2 = refl(A, D, E)
        c2 = refl((1.0, 1.0), D, Fp)
        return a2, c2
    for _ in range(200):
        m = (lo + hi) / 2
        a2, c2 = fold_ok(m)
        lo, hi = (m, hi) if a2[0] < c2[0] else (lo, m)
    E = (lo, 0.0)
    return ang(E, A, D)
