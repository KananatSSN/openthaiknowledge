"""ข้อ 12 — CA is a diameter of the small circle, so ∠ABC = 90° and AE is a diameter of the large one; ∠DEO = 15° and ∠OEB = 25°, so
∠CED = 40° and ∠ACB + ∠ADO = (180° − 40° − ∠CDE) + (∠CDE − 15°) = 125°.

The answer is the sum for ∠ODE = α and ∠OBE = β. ``check`` builds the circles and measures."""

PARAMS = {'al': 15.0, 'be': 25.0}
ANSWER = 125.0
VARIANTS = [{'al': 20.0}, {'be': 30.0}, {'al': 10.0, 'be': 35.0}]
TOL = 1e-9


def solve(al=15.0, be=25.0):
    return 180 - 2 * al - be


def check(al=15.0, be=25.0):
    import math
    pt = lambda d: (math.cos(math.radians(d)), math.sin(math.radians(d)))
    E, A, Oc = pt(0), pt(180), (0.0, 0.0)
    ang = lambda V, X, Y: math.degrees(math.acos(((X[0] - V[0]) * (Y[0] - V[0]) + (X[1] - V[1]) * (Y[1] - V[1])) / (math.dist(V, X) * math.dist(V, Y))))
    for sb, sd in ((1, -1), (-1, 1)):
        B, D = pt(sb * (180 - 2 * be)), pt(sd * (180 - 2 * al))
        d1, d2 = (D[0] - A[0], D[1] - A[1]), (B[0] - E[0], B[1] - E[1])
        den = d1[0] * d2[1] - d1[1] * d2[0]
        t = ((E[0] - A[0]) * d2[1] - (E[1] - A[1]) * d2[0]) / den
        C = (A[0] + t * d1[0], A[1] + t * d1[1])
        s = ((C[0] - E[0]) * d2[0] + (C[1] - E[1]) * d2[1]) / (d2[0] ** 2 + d2[1] ** 2)
        if t < 0 and s > 1:                    # A between C and D, B between C and E
            assert abs(ang(B, C, A) - 90) < 1e-9
            return ang(C, A, B) + ang(D, A, Oc)
    return None
