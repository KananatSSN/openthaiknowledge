"""ข้อ 43 — a = 3, b = 5 and c = 2; x = 2z, y = 1 − z and z = −1/3.

``check`` undoes the row operation and solves with determinants."""
from fractions import Fraction as F

PARAMS = {'B': (1, 1, 0)}
ANSWER = F(-2, 3)
VARIANTS = [{'B': (1, 0, 0)}, {'B': (6, 10, 1)}]


def solve(B=(1, 1, 0)):
    p, q, r = B[0], B[1] - 2 * B[0], B[2]
    # −y − z = q, −x + 2z = r, x + 2y + 3z = p
    z = F(p + r + 2 * q, 3)
    return 2 * z - r


def check(B=(1, 1, 0)):
    after = ((1, 2, 3), (0, -1, -1), (-1, 0, 2))
    A = (after[0], tuple(v + 2 * w for v, w in zip(after[1], after[0])), after[2])
    assert A[1][:2] == (2, 3)

    def det(M):
        return sum(M[0][j] * (M[1][(j + 1) % 3] * M[2][(j + 2) % 3] - M[1][(j + 2) % 3] * M[2][(j + 1) % 3]) for j in range(3))
    return F(det([(B[i], *A[i][1:]) for i in range(3)]), det(A))
