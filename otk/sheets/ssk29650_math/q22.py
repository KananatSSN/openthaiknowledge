"""ข้อ 1.22 — ∠DBC = 180 − 68 − 45 = 67°, so ∠DBG = 90 − 67 = 23°.

The answer is ∠DBG. ``check`` builds the triangle in coordinates."""

PARAMS = {'d': 68.0, 'c': 45.0}
ANSWER = 23.0
VARIANTS = [{'d': 70.0}, {'c': 50.0}, {'d': 80.0, 'c': 40.0}]
TOL = 1e-9


def solve(d=68.0, c=45.0):
    return 90 - (180 - d - c)


def check(d=68.0, c=45.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    B = (0.0, 0.0)
    b = 180 - d - c
    tb, tc = math.tan(math.radians(b)), math.tan(math.radians(c))
    x = 10 * tc / (tb + tc)
    D = (x, x * tb)
    G = (0.0, 5.0)
    return ang(B, D, G)
