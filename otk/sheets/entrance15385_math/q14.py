"""ข้อ 14 — det A = 2, det C = 24 and det B = 12, so det(A²B) = 4 · 12.

``check`` finds B in whole numbers and works each determinant out."""
from fractions import Fraction as F

PARAMS = {'C': ((30, 18), (12, 8))}
ANSWER = '4'
VARIANTS = [{'C': ((3, 4), (1, 2))}]


def solve(C=((30, 18), (12, 8))):
    b = F(C[0][0] * C[1][1] - C[0][1] * C[1][0], 2)
    return ', '.join(str(i) for i, t in enumerate((1 / b == 12, 1 / (2 * b) == 24, 4 * b == 24, 4 * b == 48), 1) if t) or 'ไม่มี'


def check(C=((30, 18), (12, 8))):
    def mul(P, Q):
        return tuple(tuple(sum(P[i][k] * Q[k][j] for k in range(2)) for j in range(2)) for i in range(2))

    def det(M):
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    A = ((3, 4), (1, 2))
    cols = [next((x, y) for x in range(-20, 21) for y in range(-20, 21) if (3 * x + 4 * y, x + 2 * y) == (C[0][j], C[1][j]))
            for j in range(2)]
    B = tuple(zip(*cols))
    assert mul(A, B) == C
    twice = tuple(tuple(2 * v for v in col) for col in zip(*B))
    truth = (F(1, det(B)) == 12, F(1, det(mul(A, B))) == 24, det(twice) == 24, det(mul(mul(A, A), B)) == 48)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'
