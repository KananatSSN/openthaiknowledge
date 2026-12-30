"""ข้อ 19 — Adding the transpose gives 3(A + Aᵗ) = M + Mᵗ = diag(6, 6, 24), so A + Aᵗ = diag(2, 2, 8) with determinant 32.

``check`` solves for the entries of A first; k is the entry 12."""
from fractions import Fraction

PARAMS = {'k': 12}
ANSWER = 32
VARIANTS = [{'k': 3}]


def solve(k=12):
    return 2 * 2 * 2 * k // 3


def check(k=12):
    M = [[3, 0, -1], [0, 3, 2], [1, -2, k]]
    # 2a_ij + a_ji = m_ij and 2a_ji + a_ij = m_ji
    A = [[Fraction(2 * M[i][j] - M[j][i], 3) for j in range(3)] for i in range(3)]
    assert all(2 * A[i][j] + A[j][i] == M[i][j] for i in range(3) for j in range(3))
    s = [[A[i][j] + A[j][i] for j in range(3)] for i in range(3)]
    return int(sum(s[0][j] * (s[1][(j + 1) % 3] * s[2][(j + 2) % 3] - s[1][(j + 2) % 3] * s[2][(j + 1) % 3]) for j in range(3)))
