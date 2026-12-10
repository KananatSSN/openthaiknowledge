"""ข้อ 7 — BC ∥ DF makes ADF equilateral like ABC, so ∠DFA = 60° (option 4); in triangle BEF, ∠FBE = 180 − 55 − 60 = 65°, so
∠FBE ≠ 60°, ∠ADF = 60° ≠ 55° and EB is not parallel to DA.

The answer is the true statement. ``check`` builds the figure in coordinates."""

PARAMS = {'bef': 55.0}
ANSWER = 4
VARIANTS = [{'bef': 60.0}, {'bef': 65.0}, {'bef': 50.0}]


def solve(bef=55.0):
    fbe = 180 - bef - 60
    sts = [fbe == 60, fbe == 60, 60 == 55, True]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else tuple(ok)


def check(bef=55.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    A, Fp = (0.0, 0.0), (10.0, 0.0)
    D = (5.0, 5 * math.sqrt(3))
    B = (4.0, 0.0)
    # E on DF with ∠BEF = bef: bisect along DF
    lo, hi = 0.0, 1.0
    E = lambda t: (Fp[0] + t * (D[0] - Fp[0]), Fp[1] + t * (D[1] - Fp[1]))
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ang(E(m), B, Fp) > bef else (lo, m)
    Ept = E(lo)
    par = lambda P, Q, R, S: abs((Q[0] - P[0]) * (S[1] - R[1]) - (Q[1] - P[1]) * (S[0] - R[0])) < 1e-6
    sts = [par(D, A, Ept, B), abs(ang(B, Fp, Ept) - 60) < 1e-6, abs(ang(D, A, Fp) - 55) < 1e-6, abs(ang(Fp, D, A) - 60) < 1e-6]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else tuple(ok)
