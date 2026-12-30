"""ข้อ 18 — ∠CAM = 90° − ∠ACN = ∠BCN, and with the parallel to AC through B the triangles give ∠AMC = ∠BMN; but ∠BMN ≈ 63.4° and
∠BNM ≈ 71.6°: only 2 and 3 are true.

``check`` measures the angles with coordinates; m is CM : CB."""
from math import acos, degrees, hypot

PARAMS = {'m': 1 / 2}
ANSWER = '2, 3'
VARIANTS = [{'m': 1 / 3}]


def solve(m=1 / 2):
    # N = (1/(1 + m), m/(1 + m)); BMN = AMC only for the middle
    return '2, 3' if m == 1 / 2 else '3'


def check(m=1 / 2):
    # C = (0, 0), B = (1, 0), A = (0, 1), M = (m, 0); CN has the direction (1, m)
    A, B, C, M, N = (0, 1), (1, 0), (0, 0), (m, 0), (1 / (1 + m), m / (1 + m))

    def angle(p, v, q):
        a, b = (p[0] - v[0], p[1] - v[1]), (q[0] - v[0], q[1] - v[1])
        return degrees(acos((a[0] * b[0] + a[1] * b[1]) / hypot(*a) / hypot(*b)))
    good = (angle(B, M, N) - angle(B, N, M), angle(A, M, C) - angle(B, M, N), angle(C, A, M) - angle(B, C, N))
    return ', '.join(k for k, d in zip('123', good) if abs(d) < 1e-9)
