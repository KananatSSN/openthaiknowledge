"""ข้อ 22 — A = [−2 1 0; 2 −1 1; 3 0 4] has det A = 3 and C₃₂ = 2, so the entry is ⅔.

``T`` is Aᵀ. ``check`` inverts A by row operations."""
from fractions import Fraction

PARAMS = {'T': ((-2, 2, 3), (1, -1, 0), (0, 1, 4))}
ANSWER = Fraction(2, 3)
VARIANTS = [{'T': ((1, 0, 2), (0, 1, 1), (3, 0, 1))}, {'T': ((2, 1, 0), (1, 1, 1), (0, 4, 1))}, {'T': ((1, 5, 0), (0, 1, 0), (0, 0, 1))}]


def solve(T):
    a, b, c = zip(*T)                                     # the rows of A
    det = a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])
    return Fraction(-(a[0] * b[2] - a[2] * b[0]), det)


def check(T):
    M = [[Fraction(T[j][i]) for j in range(3)] + [Fraction(i == j) for j in range(3)] for i in range(3)]
    for k in range(3):
        p = next(i for i in range(k, 3) if M[i][k])
        M[k], M[p] = M[p], M[k]
        M[k] = [v / M[k][k] for v in M[k]]
        for i in range(3):
            if i != k:
                M[i] = [u - M[i][k] * v for u, v in zip(M[i], M[k])]
    return M[1][5]
