"""ข้อ II.3 — equilateral triangles AXO (side 11) and MON (side 7) with A, O, N and X, O, M collinear are vertical at O; the incentres lie on
the opposite bisector rays at distances 11/√3 and 7/√3, so pq = 18/√3 and (pq)² = 108.

The answer is (pq)². ``check`` places the triangles in coordinates and computes the incentres as side-weighted vertex averages.
"""

import math

PARAMS = {"a": 11.0, "b": 7.0}
ANSWER = 108.0
VARIANTS = [{"a": 3.0, "b": 3.0}, {"b": 1.0}, {"a": 6.0, "b": 9.0}]
TOL = 1e-9


def solve(a=11.0, b=7.0):
    return (a + b) ** 2 / 3


def check(a=11.0, b=7.0):
    Z = (0.0, 0.0)

    def ray(t, r):
        return (r * math.cos(t), r * math.sin(t))

    A, X = ray(math.pi, a), ray(math.pi + math.pi / 3, a)        # A, X on two rays from O, 60° apart
    N, M = ray(0.0, b), ray(math.pi / 3, b)                      # the opposite rays: A, O, N and X, O, M collinear

    def incentre(P, Q, R):
        la, lb, lc = math.dist(Q, R), math.dist(P, R), math.dist(P, Q)
        s = la + lb + lc
        return ((la * P[0] + lb * Q[0] + lc * R[0]) / s, (la * P[1] + lb * Q[1] + lc * R[1]) / s)

    p, q = incentre(A, X, Z), incentre(M, Z, N)
    return math.dist(p, q) ** 2
