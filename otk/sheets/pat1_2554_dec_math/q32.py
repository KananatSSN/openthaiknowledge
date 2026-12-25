"""ข้อ 32 — det(I − A⁻¹) = 0 means that 1 is on the diagonal of A: 2x = 1. The diagonal is 1, −1, −½ and det A = ½. The value is
(1/8)·2·(3 − 2)(3 + 2)(3 + 1) = 5.

3 and 2 are ``c`` and ``m``. ``check`` tries x and multiplies the matrices."""
from fractions import Fraction

PARAMS = {'c': 3, 'm': 2}
ANSWER = 5
VARIANTS = [{'c': 4}, {'c': 1}, {'c': 2, 'm': 3}]


def solve(c, m):
    d = (1, -1, Fraction(-1, 2))
    top = 1
    for v in d:
        top *= c - m * v
    return top / 8 / Fraction(1, 2)


def check(c, m):
    R = range(3)
    det = lambda M: sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3]) for i in R)
    found = set()
    for k in range(1, 41):
        x = Fraction(k, 8)
        A = ((2 * x, 1, 0), (0, -1, 3), (0, 0, -x))
        d = det(A)
        inv = [[(A[(j + 1) % 3][(i + 1) % 3] * A[(j + 2) % 3][(i + 2) % 3]
                 - A[(j + 1) % 3][(i + 2) % 3] * A[(j + 2) % 3][(i + 1) % 3]) / d for j in R] for i in R]
        if det([[(i == j) - inv[i][j] for j in R] for i in R]) == 0:
            right = [[c * (i == j) - m * A[j][i] for j in R] for i in R]
            found.add(det([[sum(inv[i][t] * right[t][j] for t in R) / 2 for j in R] for i in R]))
    return found.pop() if len(found) == 1 else None
