"""ข้อ 16 — AE = BE gives ∠EAB = ∠EBA = 40°; the isosceles trapezoid has ∠ABC = 115°, so ∠ACB = 25° and ∠ADB = 25°: 50°.

The answer is ∠ACB + ∠ADB. ``check`` builds the trapezoid in coordinates."""

PARAMS = {'aeb': 100.0, 'dab': 115.0}
ANSWER = 50.0
VARIANTS = [{'aeb': 110.0}, {'dab': 120.0}, {'aeb': 90.0, 'dab': 110.0}]
TOL = 1e-9


def solve(aeb=100.0, dab=115.0):
    eab = (180 - aeb) / 2
    acb = 180 - eab - dab
    adb = 180 - dab - eab
    return acb + adb


def check(aeb=100.0, dab=115.0):
    import math
    def hit(P, a, Q, b):
        d1 = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        d2 = (math.cos(math.radians(b)), math.sin(math.radians(b)))
        den = d1[0] * d2[1] - d1[1] * d2[0]
        t = ((Q[0] - P[0]) * d2[1] - (Q[1] - P[1]) * d2[0]) / den
        return (P[0] + t * d1[0], P[1] + t * d1[1])
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    A, B = (-1.0, 0.0), (1.0, 0.0)
    eab = (180 - aeb) / 2
    C = hit(A, -eab, B, -(180 - dab))
    D = (-C[0], C[1])
    return ang(C, A, B) + ang(D, A, B)
