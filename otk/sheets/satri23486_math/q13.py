"""ข้อ 13 — in triangle CED, ∠CED = 180 − 75 − 85 = 20°; AB ∥ CD makes ∠ABD = 105°, so ∠AFB = 55°; the triangle at the crossing has
x = 180 − 20 − 55 = 105°.

The answer is x. The figure is read as the transcript describes it. ``check`` builds it in coordinates."""

PARAMS = {'fab': 20.0, 'edc': 75.0, 'ecd': 85.0}
ANSWER = 105.0
VARIANTS = [{'fab': 30.0}, {'ecd': 80.0}, {'edc': 70.0, 'ecd': 90.0}]
TOL = 1e-6
NOTE = "The figure is rebuilt from the transcript's description."


def solve(fab=20.0, edc=75.0, ecd=85.0):
    return ecd + fab


def check(fab=20.0, edc=75.0, ecd=85.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))
    def meet(P, d, Q, e):
        den = d[0] * e[1] - d[1] * e[0]
        t = ((Q[0] - P[0]) * e[1] - (Q[1] - P[1]) * e[0]) / den
        return (P[0] + t * d[0], P[1] + t * d[1])

    D = (10.0, 0.0)
    C = (D[0] - 4 * math.cos(math.radians(edc)), 4 * math.sin(math.radians(edc)))
    # E on the line (y = 0) left of D with ∠ECD = ecd
    ced = 180 - edc - ecd
    E = (C[0] - C[1] / math.tan(math.radians(ced)), 0.0)
    assert abs(ang(C, E, D) - ecd) < 1e-6
    B = (0.0, 0.0)
    dCD = (D[0] - C[0], D[1] - C[1])
    A = (B[0] - dCD[0], B[1] - dCD[1])                    # AB parallel to CD, A above B
    # F on the line with ∠FAB = fab
    lo, hi = 0.0, 50.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ang(A, (m, 0.0), B) < fab else (lo, m)
    Fp = (lo, 0.0)
    X = meet(C, (E[0] - C[0], E[1] - C[1]), A, (Fp[0] - A[0], Fp[1] - A[1]))
    return ang(X, E, Fp)
