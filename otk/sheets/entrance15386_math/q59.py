"""ข้อ 59 — A · adj A = 6I, so 6AX = B: −q = 1 and 2p + q = 0.

``check`` multiplies A²(adj A) out and solves with determinants."""
from fractions import Fraction as F

PARAMS = {'B': (1, 6, 0)}
ANSWER = 0.5
VARIANTS = [{'B': (1, 12, 0)}, {'B': (0, 6, 12)}]


def solve(B=(1, 6, 0)):
    q = -F(B[1], 6)
    return (F(B[2], 6) - q) / 2


def check(B=(1, 6, 0)):
    A = ((1, 2, 3), (0, -1, 0), (2, 1, 0))

    def mul(P, Q):
        return [[sum(P[i][k] * Q[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def det(M):
        return sum(M[0][j] * (M[1][(j + 1) % 3] * M[2][(j + 2) % 3] - M[1][(j + 2) % 3] * M[2][(j + 1) % 3]) for j in range(3))
    adj = [[A[(j + 1) % 3][(i + 1) % 3] * A[(j + 2) % 3][(i + 2) % 3] - A[(j + 1) % 3][(i + 2) % 3] * A[(j + 2) % 3][(i + 1) % 3]
            for j in range(3)] for i in range(3)]
    M = mul(mul(A, A), adj)
    return F(det([[B[i], *M[i][1:]] for i in range(3)]), det(M))
