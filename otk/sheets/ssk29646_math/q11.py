"""ข้อ 1.11 — XNM and XZY share ∠X and ∠XNM = ∠XZY, so XN/XZ = XM/XY: XN = 9 × 4.5/8.1 = 5.

The answer is XN. ``check`` builds a triangle and bisects N along XY."""

PARAMS = {'xz': 9.0, 'xy': 8.1}
ANSWER = 5.0
VARIANTS = [{'xz': 10.0}, {'xy': 9.0}, {'xz': 12.0, 'xy': 10.0}]
TOL = 1e-6


def solve(xz=9.0, xy=8.1):
    return xz * (xz / 2) / xy


def check(xz=9.0, xy=8.1):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    X = (0.0, 0.0)
    Z = (xz, 0.0)
    Y = (xy * math.cos(math.radians(70)), xy * math.sin(math.radians(70)))
    M = (xz / 2, 0.0)
    target = ang(Z, M, Y)
    u = (Y[0] / xy, Y[1] / xy)
    lo, hi = 1e-9, xy
    f = lambda t: ang((t * u[0], t * u[1]), X, M) - target
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
    return lo
