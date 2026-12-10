"""ข้อ 1.9 — tangent-chord: ∠EAC = ∠ECA = ∠ABC = 44°, so ∠AEC = 92°; in triangle ABD, ∠BAD = 180 − 44 − 31 = 105, so
∠BAC = 61 and ∠ACB = 75: the difference is 17°.

The answer is ∠AEC − ∠ACB. ``check`` places the points on a unit circle and bisects B's position."""

PARAMS = {'abc': 44.0, 'edc': 31.0}
ANSWER = 17.0
VARIANTS = [{'abc': 40.0}, {'edc': 25.0}, {'abc': 50.0, 'edc': 20.0}]
TOL = 1e-6


def solve(abc=44.0, edc=31.0):
    aec = 180 - 2 * abc
    bac = 180 - abc - edc - abc                       # ∠BAD minus ∠CAD
    acb = 180 - abc - bac
    return aec - acb


def check(abc=44.0, edc=31.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    A = (1.0, 0.0)
    C = (math.cos(math.radians(2 * abc)), math.sin(math.radians(2 * abc)))
    E = (1.0, math.tan(math.radians(abc)))                # tangents at A and C meet here

    def setup(th):
        B = (math.cos(math.radians(th)), math.sin(math.radians(th)))
        dx, dy = C[0] - B[0], C[1] - B[1]
        t = (1.0 - B[0]) / dx                               # line BC meets the tangent x = 1
        return B, (1.0, B[1] + t * dy)

    lo, hi = 2 * abc + 1.0, 359.0
    f = lambda th: ang(setup(th)[1], A, C)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > edc) == (f(lo) > edc) else (lo, m)
    B, D = setup(lo)
    assert abs(ang(B, A, C) - abc) < 1e-6
    return ang(E, A, C) - ang(C, A, B)
