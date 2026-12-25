"""ข้อ 26 — (Aᵗ)⁻¹B = [a −2; 0 1][1 0; −b 1] = [a + 2b −2; −b 1], so b = 3, a = 2; 2A + B = [2 0; −1 3], determinant 6.

``col`` is the first column of the given product. ``check`` searches whole numbers a and b."""
from fractions import Fraction

PARAMS = {'col': (8, -3)}
ANSWER = 6
VARIANTS = [{'col': (10, -3)}, {'col': (5, -2)}, {'col': (-1, 1)}]


def solve(col):
    a = col[0] + 2 * col[1]                              # b = −col[1]
    return 3 * (Fraction(2, a) + 1)                      # 2A + B is lower triangular


def check(col):
    mul = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]

    def inv(M):
        d = Fraction(M[0][0] * M[1][1] - M[0][1] * M[1][0])
        return [[M[1][1] / d, -M[0][1] / d], [-M[1][0] / d, M[0][0] / d]]
    found = []
    for a in range(-20, 21):
        for b in range(-20, 21):
            if a and b:
                A, B = inv([[a, 0], [-2, 1]]), inv([[1, 0], [b, 1]])
                At = [[A[0][0], A[1][0]], [A[0][1], A[1][1]]]
                if mul(inv(At), B) == [[col[0], -2], [col[1], 1]]:
                    M = [[2 * A[i][j] + B[i][j] for j in (0, 1)] for i in (0, 1)]
                    found.append(M[0][0] * M[1][1] - M[0][1] * M[1][0])
    return found[0] if len(found) == 1 else None
