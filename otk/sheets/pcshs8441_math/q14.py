"""ข้อ 14 — F sits 30° above O's horizontal and H 36° below; G mirrors H, so arc GF (away from E) is 180 + 30 − 36 = 174° and
∠GEF = 87°: ∠AEG = 93°.

The answer is ∠AEG. ``check`` places the points on a circle and measures."""

PARAMS = {'efo': 30.0, 'dhi': 36.0}
ANSWER = 93.0
VARIANTS = [{'efo': 40.0}, {'dhi': 20.0}, {'efo': 25.0, 'dhi': 50.0}]
TOL = 1e-9


def solve(efo=30.0, dhi=36.0):
    return (180 - efo + dhi) / 2


def check(efo=30.0, dhi=36.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    p = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    E, Fp = p(180 - efo), p(efo)
    H, G = p(-dhi), p(180 + dhi)
    A = (E[0] - 1.0, E[1])
    D = (H[0] + 1.0, H[1])
    Ipt = (H[0] * 1.5, H[1] * 1.5)
    assert abs(ang(Fp, E, (0.0, 0.0)) - efo) < 1e-9 and abs(ang(H, D, Ipt) - dhi) < 1e-9
    return ang(E, A, G)
