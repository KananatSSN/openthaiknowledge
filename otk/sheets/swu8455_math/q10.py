"""ข้อ 10 — AE = BE with ∠AEB = 60° makes ABE equilateral, so BE = BC and ∠EBC = 30°: ∠BEC = (180 − 30)/2 = 75°.

The answer is ∠BEC. ``check`` places E in the square."""

PARAMS = {'aeb': 60.0}
ANSWER = 75.0
VARIANTS = [{'aeb': 90.0}, {'aeb': 75.0}, {'aeb': 120.0}]
TOL = 1e-6


def solve(aeb=60.0):
    import math
    # B = (0, 0), C = (1, 0), A = (0, 1); E on y = 1/2 at x = d with ∠AEB = aeb
    d = 0.5 / math.tan(math.radians(aeb / 2))
    be, ec = math.hypot(d, 0.5), math.hypot(1 - d, 0.5)
    c = (be * be + ec * ec - 1) / (2 * be * ec)
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def check(aeb=60.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))
    A, B, C, D = (0.0, 1.0), (0.0, 0.0), (1.0, 0.0), (1.0, 1.0)
    lo, hi = 1e-9, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ang((m, 0.5), A, B) > aeb else (lo, m)
    E = (lo, 0.5)
    assert abs(math.dist(E, C) - math.dist(E, D)) < 1e-9
    return ang(E, B, C)
