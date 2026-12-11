"""ข้อ 6 — A + B has rows a₁, a₂ + 2a₁, 2a₃: adding a multiple of row 1 leaves det alone and doubling row 3 doubles
it, so det(A + B) = 2·10 = 20.

B = [0; k·a₁; m·a₃]; det(A + B) = (1 + m)·det A. ``check`` builds a concrete integer A with det A = ``det_a`` and takes
the determinant of A + B by cofactor expansion."""
from fractions import Fraction

PARAMS = {'det_a': 10, 'k': 2, 'm': 1}
ANSWER = 20
VARIANTS = [{'m': 2}, {'k': 5, 'm': 0}, {'det_a': -3, 'm': 3}]


def solve(det_a=10, k=2, m=1):
    return (1 + m) * det_a


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def check(det_a=10, k=2, m=1):
    U = [[1, 2, -1], [0, 1, 3], [2, 1, 0]]            # det U = −11 + … ; rescale a row to hit det_a
    d = det3(U)
    A = [[Fraction(x) for x in row] for row in U]
    A[1] = [x * Fraction(det_a, d) for x in A[1]]
    assert det3(A) == det_a
    B = [[0, 0, 0], [k * x for x in A[0]], [m * x for x in A[2]]]
    S = [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
    return det3(S)
