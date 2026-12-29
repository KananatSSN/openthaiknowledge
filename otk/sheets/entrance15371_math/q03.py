"""ข้อ 3 — the cofactor gives y = −3, det A = 2x − y = 1 gives x = −1, and det(A + I) = 6.

``check`` tries whole x and y with determinants from the diagonals."""
from fractions import Fraction as F

PARAMS = {'det': 1, 'cof': 3}
ANSWER = 6
VARIANTS = [{'det': 3}, {'cof': 5}]


def solve(det=1, cof=3):
    y = -cof
    x = F(det + y, 2)
    return 2 * (3 * (x + 1) - y)


def check(det=1, cof=3):
    def full(m):
        return sum(m[0][j] * (m[1][(j + 1) % 3] * m[2][(j + 2) % 3] - m[1][(j + 2) % 3] * m[2][(j + 1) % 3]) for j in range(3))
    out = set()
    for x in range(-20, 21):
        for y in range(-20, 21):
            A = ((x, y, 0), (1, 2, 0), (-1, -x, 1))
            if full(A) == det and -(A[0][1] * A[2][2] - A[0][2] * A[2][1]) == cof:
                out.add(full([[v + (i == j) for j, v in enumerate(r)] for i, r in enumerate(A)]))
    v, = out
    return v
