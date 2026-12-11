"""ข้อ 18 — the quotient is Cramer's z, so the system has matrix [1 2 1; 2 −3 4; 1 0 2] and right side (4, −1, 1)
(the column replaced in the numerator). Then x = 3, y = 1, and x + y = 4.

``check`` solves the same system by Gaussian elimination in fractions."""
from fractions import Fraction

PARAMS = {'A': ((1, 2, 1), (2, -3, 4), (1, 0, 2)), 'rhs': (4, -1, 1)}
ANSWER = 4
VARIANTS = [{'rhs': (1, 1, 1)}, {'rhs': (0, 6, -3)}, {'A': ((2, 1, 0), (1, 3, 1), (0, 1, 4)), 'rhs': (3, 5, 7)}]


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def solve(A=((1, 2, 1), (2, -3, 4), (1, 0, 2)), rhs=(4, -1, 1)):
    D = det3(A)
    if D == 0:
        return None
    col = lambda j: [[rhs[i] if k == j else A[i][k] for k in range(3)] for i in range(3)]
    return Fraction(det3(col(0)) + det3(col(1)), D)


def check(A=((1, 2, 1), (2, -3, 4), (1, 0, 2)), rhs=(4, -1, 1)):
    M = [[Fraction(x) for x in row] + [Fraction(r)] for row, r in zip(A, rhs)]
    for i in range(3):
        p = next(r for r in range(i, 3) if M[r][i] != 0)
        M[i], M[p] = M[p], M[i]
        M[i] = [x / M[i][i] for x in M[i]]
        for r in range(3):
            if r != i:
                M[r] = [x - M[r][i] * y for x, y in zip(M[r], M[i])]
    return M[0][3] + M[1][3]
