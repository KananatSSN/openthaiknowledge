"""ข้อ 21 — with d = det A: d³ − 2d² − 3d = 0, d = 3. ก: 7/3 − 3 < 0. ข: adj B = A/3, so 2A − 3 adj B = A with determinant 3, not 2:
only ก.

The condition is d³ − pd² − qd = 0; k is the 7, m the 3 before adj B and ``claim`` the 2. ``check`` works with an actual
matrix of determinant d."""
import math
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3, 'k': 7, 'm': 3, 'claim': 2}
ANSWER = 'ก'
VARIANTS = [{'claim': 3}, {'p': 0, 'q': 4}, {'p': 3, 'q': 4, 'claim': Fraction(125, 16)}]


def solve(p, q, k, m, claim):
    d = Fraction(p + math.isqrt(p * p + 4 * q), 2)
    return ('ก' if k / d < d else '') + ('ข' if (2 - m / d) ** 3 * d == claim else '') or 'ไม่มี'


def check(p, q, k, m, claim):
    R = range(3)

    def det(M):
        return sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3]) for i in R)

    def adj(M):
        co = lambda i, j: (M[(i + 1) % 3][(j + 1) % 3] * M[(i + 2) % 3][(j + 2) % 3]
                           - M[(i + 1) % 3][(j + 2) % 3] * M[(i + 2) % 3][(j + 1) % 3])
        return [[co(j, i) for j in R] for i in R]
    for d in range(1, 50):
        A = [[d, 1, 0], [d, 2, 2], [0, 0, 1]]
        prod = [[sum(A[i][t] * adj(A)[t][j] for t in R) for j in R] for i in R]
        if det(A) == d and det(prod) - p * d * d - q * d == 0:
            B = [[Fraction(v, d) for v in row] for row in adj(A)]
            C = [[2 * A[i][j] - m * adj(B)[i][j] for j in R] for i in R]
            return ('ก' if k * det(B) - det(list(zip(*A))) < 0 else '') + ('ข' if det(C) == claim else '') or 'ไม่มี'
    return None
