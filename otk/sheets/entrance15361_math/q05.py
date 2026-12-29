"""ข้อ 5 — adj B = det(B)·B⁻¹ = det(B)·A/c, so adj B = A/m means det B = c/m and det A = c³/det B.

``check`` takes a triangular B with that determinant, builds A = cB⁻¹ and tests adj B = A/m on it."""
from fractions import Fraction as F

PARAMS = {'c': 3, 'm': 3}
ANSWER = 27
VARIANTS = [{'c': 2, 'm': 2}, {'c': 6, 'm': 3}]


def solve(c=3, m=3):
    return c ** 2 * m


def _cof(B, i, j):
    r, s = [k for k in range(3) if k != i], [k for k in range(3) if k != j]
    return (-1) ** (i + j) * (B[r[0]][s[0]] * B[r[1]][s[1]] - B[r[0]][s[1]] * B[r[1]][s[0]])


def check(c=3, m=3):
    B = [[F(c, m), 2, 1], [0, 1, 5], [0, 0, 1]]
    adj = [[_cof(B, j, i) for j in range(3)] for i in range(3)]
    A = [[m * v for v in row] for row in adj]
    for i in range(3):
        for j in range(3):
            assert sum(A[i][k] * B[k][j] for k in range(3)) == (c if i == j else 0)
    return sum(A[0][j] * _cof(A, 0, j) for j in range(3))
