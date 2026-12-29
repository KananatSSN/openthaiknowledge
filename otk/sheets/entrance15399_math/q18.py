"""ข้อ 18 — AC² = 2000 − 800√3; the right triangle has AC²/4 = 500 − 200√3 and ABC has 200.

``check`` places the corners and uses their coordinates."""
from math import cos, pi, sin, sqrt

PARAMS = {'deg': 30}
ANSWER = 700 - 200 * sqrt(3)
VARIANTS = [{'deg': 60}]


def solve(deg=30):
    t = deg * pi / 180
    return (2000 - 1600 * cos(t)) / 4 + 400 * sin(t)


def check(deg=30):
    t = deg * pi / 180
    A, B, C = (0, 0), (40, 0), (40 - 20 * cos(t), 20 * sin(t))
    m = (C[0] / 2, C[1] / 2)
    D = (m[0] - m[1], m[1] + m[0])              # half of AC, turned a quarter about its middle
    if abs((D[0] - A[0]) * (D[0] - C[0]) + (D[1] - A[1]) * (D[1] - C[1])) > 1e-9:
        return None
    P = (A, B, C, D, A)
    return sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:])) / 2
