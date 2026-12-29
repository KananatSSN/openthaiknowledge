"""ข้อ 38 — the medians meet at (7/3, 2), so x − y = 1/3.

``check`` crosses two medians."""
from fractions import Fraction as F

PARAMS = {'C': (5, 4)}
ANSWER = '1'
VARIANTS = [{'C': (5, 6)}, {'C': (5, 3)}]
_O = (-1, 1, -2, 2)                             # 3x − 3y + k = 0


def solve(C=(5, 4)):
    x, y = -1 + 3 + C[0], 2 + 0 + C[1]
    return ', '.join(str(i) for i, k in enumerate(_O, 1) if x - y + k == 0)


def check(C=(5, 4)):
    A, B = (-1, 2), (3, 0)
    p, q = (F(B[0] + C[0], 2), F(B[1] + C[1], 2)), (F(A[0] + C[0], 2), F(A[1] + C[1], 2))
    u, w = (p[0] - A[0], p[1] - A[1]), (q[0] - B[0], q[1] - B[1])
    t = ((B[0] - A[0]) * w[1] - (B[1] - A[1]) * w[0]) / (u[0] * w[1] - u[1] * w[0])
    x, y = A[0] + t * u[0], A[1] + t * u[1]
    return ', '.join(str(i) for i, k in enumerate(_O, 1) if 3 * x - 3 * y + k == 0)
