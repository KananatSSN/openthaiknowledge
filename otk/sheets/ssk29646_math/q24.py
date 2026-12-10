"""ข้อ 1.24 — the contact triangle's angle at S is 90 − P/2 = 90 − (180 − α − β)/2 = (α + β)/2 (option 1).

The answer is γ for the given α, β. ``check`` builds the incircle's touching points."""

PARAMS = {'alpha': 70.0, 'beta': 50.0}
ANSWER = 60.0
VARIANTS = [{'alpha': 80.0}, {'beta': 30.0}, {'alpha': 45.0, 'beta': 65.0}]
TOL = 1e-6


def solve(alpha=70.0, beta=50.0):
    return (alpha + beta) / 2


def check(alpha=70.0, beta=50.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    Q, R = (0.0, 0.0), (10.0, 0.0)
    ta, tb = math.tan(math.radians(alpha)), math.tan(math.radians(beta))
    px = 10 * tb / (ta + tb)
    P = (px, px * ta)
    a, b, c = math.dist(Q, R), math.dist(R, P), math.dist(P, Q)
    s = (a + b + c) / 2
    S = (s - b, 0.0)                                   # QS = s − RP
    t = (s - a) / b                                    # PT = s − QR along PR
    T = (P[0] + t * (R[0] - P[0]), P[1] + t * (R[1] - P[1]))
    u = (s - b) / c                                    # QU = s − RP along QP
    U = (Q[0] + u * (P[0] - Q[0]), Q[1] + u * (P[1] - Q[1]))
    return ang(S, T, U)
