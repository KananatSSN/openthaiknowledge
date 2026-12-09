"""ข้อ 1 — AE is a diameter, so ∠ABE = 90° (angle in a semicircle); with ∠ABC = 45° and C between A and E, ∠CBE = 45°.

The answer is ∠CBE in degrees. ``solve`` uses the semicircle angle; ``check`` places A, E, B on a unit circle, finds C on the arc with
∠ABC as given, and measures ∠CBE."""

PARAMS = {'abc': 45.0}
ANSWER = 45.0
VARIANTS = [{'abc': 30.0}, {'abc': 60.0}, {'abc': 20.0}]
TOL = 1e-6


def solve(abc=45.0):
    return 90.0 - abc


def check(abc=45.0):
    import math
    A, E, B = (-1.0, 0.0), (1.0, 0.0), (math.cos(2.2), math.sin(2.2))

    def ang(P, Q, R):
        u, v = (P[0] - Q[0], P[1] - Q[1]), (R[0] - Q[0], R[1] - Q[1])
        return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))

    lo, hi = math.pi, 2 * math.pi                # C on the lower arc from A to E
    for _ in range(200):
        m = (lo + hi) / 2
        C = (math.cos(m), math.sin(m))
        lo, hi = (m, hi) if ang(A, B, C) < abc else (lo, m)
    C = (math.cos(lo), math.sin(lo))
    return ang(C, B, E)
