"""ข้อ 19 — BE = BC + 2BA = −CB + 2(CA − CB) = −3CB + 2CA.

``check`` puts a triangle on the plane and solves for a and b."""
from fractions import Fraction as F

PARAMS = {'k': 2}
ANSWER = 5
VARIANTS = [{'k': 1}, {'k': 3}]


def solve(k=2):
    return k - (-1 - k)


def check(k=2):
    A, B, C = (1, 5), (-2, 0), (7, 1)

    def to(p, q):
        return q[0] - p[0], q[1] - p[1]
    ba = to(B, A)
    E = C[0] + k * ba[0], C[1] + k * ba[1]
    (p, q), (r, s), (x, y) = to(C, B), to(C, A), to(B, E)
    det = p * s - q * r
    return F(p * y - q * x, det) - F(x * s - y * r, det)
