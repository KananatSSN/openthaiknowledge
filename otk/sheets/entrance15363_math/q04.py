"""ข้อ 4 — subtracting gives 3B, so B = [[1, 1], [3, 7]] and A = [[3, 2], [2, 2]]; det(2A⁻¹B) = 4 det B/det A.

``check`` multiplies the matrices out."""
from fractions import Fraction as F

PARAMS = {'P': (5, 4, 8, 16), 'Q': (2, 1, -1, -5), 'k': 2}
ANSWER = 8
VARIANTS = [{'k': 3}, {'P': (5, 4, 8, 13), 'Q': (2, 1, -1, -8), 'k': 1}]


def _parts(P, Q):
    B = [F(p - q, 3) for p, q in zip(P, Q)]
    return [q + b for q, b in zip(Q, B)], B


def solve(P=(5, 4, 8, 16), Q=(2, 1, -1, -5), k=2):
    A, B = _parts(P, Q)
    return k * k * (B[0] * B[3] - B[1] * B[2]) / (A[0] * A[3] - A[1] * A[2])


def check(P=(5, 4, 8, 16), Q=(2, 1, -1, -5), k=2):
    A, B = _parts(P, Q)
    assert all(a + 2 * b == p for a, b, p in zip(A, B, P))
    d = A[0] * A[3] - A[1] * A[2]
    inv = [A[3] / d, -A[1] / d, -A[2] / d, A[0] / d]
    M = [k * (inv[0] * B[0] + inv[1] * B[2]), k * (inv[0] * B[1] + inv[1] * B[3]),
         k * (inv[2] * B[0] + inv[3] * B[2]), k * (inv[2] * B[1] + inv[3] * B[3])]
    return M[0] * M[3] - M[1] * M[2]
