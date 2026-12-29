"""ข้อ 14 — det A · det(B − 2Cᵗ) = (−3)³/det A gives −3, and 2C − Bᵗ is minus its transpose: 3.

``check`` takes a triangular A and works out B − 2Cᵗ."""
from fractions import Fraction as F

PARAMS = {'d': -3, 'k': -3}
ANSWER = 3
VARIANTS = [{'d': 3, 'k': 3}, {'d': 1, 'k': 2}]


def solve(d=-3, k=-3):
    return -F(k ** 3, d * d)


def check(d=-3, k=-3):
    # A = [[d, 1, 0], [0, 1, 1], [0, 0, 1]]; its inverse, then M = (Aᵗ)⁻¹ · kA⁻¹
    A = [[d, 1, 0], [0, 1, 1], [0, 0, 1]]
    inv = [[F(1, d), F(-1, d), F(1, d)], [0, 1, -1], [0, 0, 1]]
    for i in range(3):
        for j in range(3):
            assert sum(A[i][m] * inv[m][j] for m in range(3)) == (i == j)
    M = [[k * sum(inv[m][i] * inv[m][j] for m in range(3)) for j in range(3)] for i in range(3)]
    N = [[-M[j][i] for j in range(3)] for i in range(3)]
    return sum(N[0][i] * (N[1][(i + 1) % 3] * N[2][(i + 2) % 3] - N[1][(i + 2) % 3] * N[2][(i + 1) % 3]) for i in range(3))
