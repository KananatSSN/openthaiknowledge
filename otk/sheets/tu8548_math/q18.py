"""ข้อ 18 — ∠AEB = 180 − (A + B)/2 and ∠DFC = 180 − (C + D)/2 add to 180° (ก holds); ∠AHD + ∠CGB = 360 − (A + B + C + D)/2 = 180°, so
ข fails; E and F are opposite angles summing to 180°, so EHFG is cyclic (ค holds): option 3.

The answer is the option. The quadrilateral is given by coordinates (A, B, C, D anticlockwise). ``solve`` uses the angle formulas;
``check`` intersects the bisectors and tests the four points for a common circle."""

PARAMS = {'quad': ((0.0, 0.0), (10.0, 0.0), (8.0, 6.0), (1.0, 7.0))}
ANSWER = 3
VARIANTS = [{'quad': ((0.0, 0.0), (9.0, 0.0), (7.0, 5.0), (2.0, 6.0))}, {'quad': ((0.0, 0.0), (12.0, 0.0), (10.0, 4.0), (-1.0, 8.0))}, {'quad': ((0.0, 0.0), (8.0, 1.0), (9.0, 7.0), (0.5, 5.0))}]
NOTE = "Statement ค's 'only one circle' holds whenever the four points are concyclic and not collinear."


def solve(quad=((0.0, 0.0), (10.0, 0.0), (8.0, 6.0), (1.0, 7.0))):
    import math
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    A, B, C, D = quad
    a, b, c, d = ang(A, D, B), ang(B, A, C), ang(C, B, D), ang(D, C, A)
    aeb, dfc = 180 - (a + b) / 2, 180 - (c + d) / 2
    ahd, cgb = 180 - (a + d) / 2, 180 - (b + c) / 2
    g1 = abs(aeb + dfc - 180) < 1e-9
    g2 = ahd + cgb < 180 - 1e-9
    g3 = abs(aeb + dfc - 180) < 1e-9
    return {(True, True, True): 1, (True, True, False): 2, (True, False, True): 3, (False, True, True): 4}.get((bool(g1), bool(g2), bool(g3)), 0)


def check(quad=((0.0, 0.0), (10.0, 0.0), (8.0, 6.0), (1.0, 7.0))):
    import math
    def bis(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        nu, nw = math.hypot(*u), math.hypot(*w)
        return (u[0] / nu + w[0] / nw, u[1] / nu + w[1] / nw)
    def meet(P, d, Q, e):
        den = d[0] * e[1] - d[1] * e[0]
        t = ((Q[0] - P[0]) * e[1] - (Q[1] - P[1]) * e[0]) / den
        return (P[0] + t * d[0], P[1] + t * d[1])
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    A, B, C, D = quad
    bA, bB, bC, bD = bis(A, D, B), bis(B, A, C), bis(C, B, D), bis(D, C, A)
    E, Fp = meet(A, bA, B, bB), meet(C, bC, D, bD)
    H, G = meet(A, bA, D, bD), meet(B, bB, C, bC)
    g1 = abs(ang(E, A, B) + ang(Fp, D, C) - 180) < 1e-6
    g2 = ang(H, A, D) + ang(G, C, B) < 180 - 1e-6
    ax, ay, bx, by, cx, cy = *E, *H, *Fp
    dd = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ox = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / dd
    oy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / dd
    g3 = abs(math.hypot(G[0] - ox, G[1] - oy) - math.hypot(ax - ox, ay - oy)) < 1e-6
    return {(True, True, True): 1, (True, True, False): 2, (True, False, True): 3, (False, True, True): 4}.get((bool(g1), bool(g2), bool(g3)), 0)
