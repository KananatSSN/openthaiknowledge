"""ข้อ 11 — X = [2; −1; 2]. (2A + B)X = 2C + BX, whose entries add to 2·3 + (3 + 2 − 2) = 9.

``C`` is the right side. ``check`` uses Cramer's rule and multiplies 2A + B out."""
from fractions import Fraction

PARAMS = {'C': (2, -2, 3)}
ANSWER = 9
VARIANTS = [{'C': (0, 0, 5)}, {'C': (1, 1, 1)}, {'C': (4, -1, 0)}]


def solve(C):
    p, q, r = C
    x = Fraction(2 * r - 3 * q - p, 5)
    z = q + 2 * x
    y = r - 2 * z
    return 2 * sum(C) + 4 * x + 3 * y - z                 # 4, 3 and −1 are the column sums of B


def check(C):
    A = ((1, 2, 1), (-2, 0, 1), (0, 1, 2))
    B = ((1, -1, 0), (2, 0, -1), (1, 4, 0))

    def det(m):
        (a, b, c), (d, e, f), (g, h, i) = m
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    X = [Fraction(det([[C[i] if j == k else A[i][j] for j in range(3)] for i in range(3)]), det(A)) for k in range(3)]
    return sum((2 * A[i][j] + B[i][j]) * X[j] for i in range(3) for j in range(3))
