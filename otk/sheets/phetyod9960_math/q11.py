"""ข้อ 11 — A(B − I) = B gives A = [[3/2, 0], [1/4, 1/2]], so 4ad − bc = 3.

``check`` uses A = I + (B − I)⁻¹ and tests A + B = AB."""
from fractions import Fraction

PARAMS = {'p': 3}
ANSWER = 3
VARIANTS = [{'p': 5}]


def solve(p=3):
    # rows of A(B − I) = B with B − I = [[p − 1, 0], [1, −2]]
    b, d = Fraction(0, -2), Fraction(-1, -2)
    a, c = (p - b) / Fraction(p - 1), (1 - d) / Fraction(p - 1)
    return 4 * a * d - b * c


def check(p=3):
    M = ((p - 1, 0), (1, -2))
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    A = [[1 + Fraction(M[1][1], det), Fraction(-M[0][1], det)], [Fraction(-M[1][0], det), 1 + Fraction(M[0][0], det)]]
    B = ((p, 0), (1, -1))
    for i in (0, 1):
        for j in (0, 1):
            assert A[i][j] + B[i][j] == sum(A[i][k] * B[k][j] for k in (0, 1))
    return 4 * A[0][0] * A[1][1] - A[0][1] * A[1][0]
