"""ข้อ 21 — A + 6A⁻¹ is triangular with the diagonal 1 + 6, 2 + 3, 3 + 2: the determinant is 175.

``check`` computes the inverse by solving; k is the 6."""
from fractions import Fraction

PARAMS = {'k': 6}
ANSWER = 175
VARIANTS = [{'k': 12}]


def solve(k=6):
    return (1 + k) * (2 + k // 2) * (3 + k // 3)


def check(k=6):
    A = [[1, 1, 1], [0, 2, 2], [0, 0, 3]]
    M = [[Fraction(v) for v in row] + [Fraction(i == j) for j in range(3)] for i, row in enumerate(A)]
    for i in range(3):
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(3):
            if r != i:
                M[r] = [v - M[r][i] * w for v, w in zip(M[r], M[i])]
    s = [[A[i][j] + k * M[i][j + 3] for j in range(3)] for i in range(3)]
    return int(sum(s[0][j] * (s[1][(j + 1) % 3] * s[2][(j + 2) % 3] - s[1][(j + 2) % 3] * s[2][(j + 1) % 3]) for j in range(3)))
