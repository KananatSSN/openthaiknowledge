"""ข้อ 26 — D is the midpoint of arc BC, so the diameter DE is perpendicular to BC; it meets AB at F with ∠AFE = 90° − ∠B = 47°.

The answer is ∠AFE for angles B and C. ``check`` places the triangle on a circle and measures."""

PARAMS = {'B': 43.0, 'C': 67.0}
ANSWER = 47.0
VARIANTS = [{'B': 50.0, 'C': 60.0}, {'B': 30.0, 'C': 80.0}, {'B': 55.0, 'C': 70.0}]
TOL = 1e-9


def solve(B=43.0, C=67.0):
    return 90 - B


def check(B=43.0, C=67.0):
    import math
    A_ = 180 - B - C
    pt = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    # place B and C symmetric about the downward vertical
    Bp = pt(-90 - A_)
    Ap = pt(-90 + A_ + 2 * B)
    D = pt(-90)
    E = pt(90)
    def meet(P, Q, U, W):
        d1, d2 = (Q[0] - P[0], Q[1] - P[1]), (W[0] - U[0], W[1] - U[1])
        den = d1[0] * d2[1] - d1[1] * d2[0]
        t = ((U[0] - P[0]) * d2[1] - (U[1] - P[1]) * d2[0]) / den
        return (P[0] + t * d1[0], P[1] + t * d1[1])
    Fp = meet(Ap, Bp, D, E)
    u, w = (Ap[0] - Fp[0], Ap[1] - Fp[1]), (E[0] - Fp[0], E[1] - Fp[1])
    ang = math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    # sanity: AD bisects angle A, the angle B is as given
    return ang
