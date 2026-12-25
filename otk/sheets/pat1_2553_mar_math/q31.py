"""ข้อ 31 — A = (2P − Q)/3 = [−1 0; 2 4] and B = 2A − P = [2 4; −1 2]: det A = −4, det B = 8 and (−4)⁴/8 = 32.

``P`` and ``Q`` are the right sides. ``check`` multiplies the matrices."""
from fractions import Fraction

PARAMS = {'P': ((-4, -4), (5, 6)), 'Q': ((-5, -8), (4, 0))}
ANSWER = 32
VARIANTS = [{'P': ((1, 0), (0, 1))}, {'Q': ((1, 1), (1, 3))}, {'P': ((2, 1), (0, 5)), 'Q': ((-2, 1), (3, 1))}]


def solve(P, Q):
    det = lambda M: M[0][0] * M[1][1] - M[0][1] * M[1][0]
    A = [[Fraction(2 * p - q, 3) for p, q in zip(r, s)] for r, s in zip(P, Q)]
    B = [[Fraction(p - 2 * q, 3) for p, q in zip(r, s)] for r, s in zip(P, Q)]
    return det(A) ** 4 / det(B)


def check(P, Q):
    R = (0, 1)
    mul = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in R) for j in R] for i in R]
    B = [[Fraction(P[i][j] - 2 * Q[i][j]) / 3 for j in R] for i in R]
    A = [[Q[i][j] + 2 * B[i][j] for j in R] for i in R]
    assert all(2 * A[i][j] - B[i][j] == P[i][j] for i in R for j in R)
    (a, b), (c, d) = B
    e = a * d - b * c
    M = mul(mul(mul(A, A), mul(A, A)), [[d / e, -b / e], [-c / e, a / e]])
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]
