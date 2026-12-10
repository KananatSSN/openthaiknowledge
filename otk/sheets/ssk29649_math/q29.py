"""ข้อ 1.29 — ∠ABC = ∠ADC = 35°, so BC makes 145° with BF; BEF is equilateral (∠EBF = 60°): ∠CBE = 145 − 60 = 85°.

The answer is ∠CBE. ``check`` builds the parallelogram and the triangle in coordinates."""

PARAMS = {'d': 35.0, 'e': 60.0, 'f': 60.0}
ANSWER = 85.0
VARIANTS = [{'d': 40.0}, {'e': 70.0, 'f': 50.0}, {'d': 25.0}]
TOL = 1e-6


def solve(d=35.0, e=60.0, f=60.0):
    return 180 - d - (180 - e - f)


def check(d=35.0, e=60.0, f=60.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    A, B = (0.0, 5.0), (8.0, 5.0)
    C = (B[0] + 4 * math.cos(math.radians(-(180 - d))), B[1] + 4 * math.sin(math.radians(-(180 - d))))
    ebf = 180 - e - f
    E = (B[0] + 3 * math.cos(math.radians(-ebf)), B[1] + 3 * math.sin(math.radians(-ebf)))
    assert abs(ang(B, A, C) - d) < 1e-9
    return ang(B, C, E)
