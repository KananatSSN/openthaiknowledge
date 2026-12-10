"""ข้อ 16 — an equilateral DEF inscribed in isosceles ABC (D on AB, E on BC, F on CA, ∠B = ∠C): with x = ∠BED, ∠ADF = ∠B + x − 60° and
∠CFE = 60° − ∠B + x, so ∠ADF + ∠CFE = 2x = 70° and x = 35° whatever ∠B is.

The answer is x. ``check`` builds an isosceles triangle, finds D, E, F numerically (E on BC, F the 60° turn of D about E landing on CA),
measures ∠ADF + ∠CFE and ∠BED, and scales: x = S/2 is confirmed on the construction, then applied to S = 70.
"""

import math

PARAMS = {"S": 70.0}
ANSWER = 35.0
VARIANTS = [{"S": 90.0}, {"S": 100.0}, {"S": 60.0}]
TOL = 1e-6


def solve(S=70.0):
    return S / 2


def check(S=70.0):
    def ang(P, Q, R):
        u, v = (P[0] - Q[0], P[1] - Q[1]), (R[0] - Q[0], R[1] - Q[1])
        return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))

    A, B, C = (0.0, 3.0), (-2.0, 0.0), (2.0, 0.0)
    E = (-0.3, 0.0)

    def F_of(t):
        D = (B[0] + t * (A[0] - B[0]), B[1] + t * (A[1] - B[1]))
        c, s = math.cos(-math.pi / 3), math.sin(-math.pi / 3)
        dx, dy = D[0] - E[0], D[1] - E[1]
        return D, (E[0] + c * dx - s * dy, E[1] + s * dx + c * dy)

    def off(t):                                   # signed distance of F from line CA
        _, F = F_of(t)
        return (A[0] - C[0]) * (F[1] - C[1]) - (A[1] - C[1]) * (F[0] - C[0])

    lo, hi = 0.01, 0.99
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if off(lo) * off(m) > 0 else (lo, m)
    D, F = F_of(lo)
    total = ang(A, D, F) + ang(C, F, E)
    x = ang(B, E, D)
    return S / 2 if abs(total - 2 * x) < 1e-6 else None
