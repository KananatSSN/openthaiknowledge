"""ข้อ 25 — AᵗB(I − C/2) has determinant 9 · det(I − C/2) = −27, and C − 2I = −2(I − C/2).

``check`` builds matrices with these determinants and multiplies out."""
from fractions import Fraction as F

PARAMS = {'a': 3, 'b': 3, 'value': -27}
ANSWER = -12
VARIANTS = [{'value': 18}, {'a': 1}]


def solve(a=3, b=3, value=-27):
    return 4 * F(value, a * b)


def check(a=3, b=3, value=-27):
    def mul(P, Q):
        return [[sum(P[i][k] * Q[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

    def det(M):
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    AtB = mul([[1, 0], [2, a]], [[b, 5], [0, 1]])
    for k in range(-200, 201):
        C = [[F(k, 2), 3], [0, 1]]
        P = mul(AtB, C)
        if det([[AtB[i][j] - P[i][j] / 2 for j in range(2)] for i in range(2)]) == value:
            return det([[C[0][0] - 2, C[0][1]], [C[1][0], C[1][1] - 2]])
