"""ข้อ 27 — DE ∥ AC makes ∠AED = ∠EAC = x, and ∠ACE = 2x with the right angle at E gives x = 30°; ∠DAB = 2x = 60°, and the exterior
angle DBC exceeds ∠ADB by exactly ∠DAB: 60°.

The answer is ∠DBC − ∠ADB. ``k`` from ∠ACE = k·∠AED. ``check`` builds the figure and measures."""

PARAMS = {'k': 2}
ANSWER = 60.0
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 5}]
TOL = 1e-6


def solve(k=2):
    return 2 * 90 / (1 + k)


def check(k=2):
    import math

    def meet(P, a, Q, b):
        d1, d2 = (math.cos(a), math.sin(a)), (math.cos(b), math.sin(b))
        den = d1[0] * d2[1] - d1[1] * d2[0]
        t = ((Q[0] - P[0]) * d2[1] - (Q[1] - P[1]) * d2[0]) / den
        return (P[0] + t * d1[0], P[1] + t * d1[1])

    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))

    A, C = (0.0, 0.0), (1.0, 0.0)
    lo, hi = 0.1, 180 / (k + 1) - 0.01
    for _ in range(200):
        x = (lo + hi) / 2
        E = meet(A, math.radians(x), C, math.radians(180 - k * x))
        lo, hi = (x, hi) if ang(E, A, C) > 90 else (lo, x)
    x = lo
    E = meet(A, math.radians(x), C, math.radians(180 - k * x))
    D = meet(A, math.radians(2 * x), E, math.pi)            # on the line through E parallel to AC
    B = (0.4, 0.0)
    return ang(B, D, C) - ang(D, A, B)
