"""ข้อ 12 — AB = AE and D the midpoint of BE make AD ⊥ BE, so ∠ADE = 90°; DC ∥ AB makes 180 − 40 = 140° with DE: x = 230°.

The answer is the reflex angle x. ``check`` places the points and adds the two measured angles."""

PARAMS = {'abd': 40.0}
ANSWER = 230.0
VARIANTS = [{'abd': 50.0}, {'abd': 30.0}, {'abd': 65.0}]
TOL = 1e-9


def solve(abd=40.0):
    return 90 + 180 - abd


def check(abd=40.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    B, D, E = (-1.0, 0.0), (0.0, 0.0), (1.0, 0.0)
    A = (0.0, math.tan(math.radians(abd)))
    C = (D[0] - (A[0] - B[0]), D[1] - (A[1] - B[1]))        # DC parallel to AB, pointing down-left
    assert abs(ang(B, A, D) - abd) < 1e-9
    return ang(D, A, E) + ang(D, E, C)
