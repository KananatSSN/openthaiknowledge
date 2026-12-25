"""ข้อ 4 — the last row is (−2, 5, 3) − z·(second row), so it can be replaced by (−2, 5, 3): the determinant is 60.

``rhs`` are the right sides. ``check`` solves the system and puts x and y in."""
from fractions import Fraction

PARAMS = {'rhs': (-2, 5, 3)}
ANSWER = 60
VARIANTS = [{'rhs': (1, 5, -4)}, {'rhs': (0, 0, 5)}, {'rhs': (3, -1, 7)}]


def det(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def solve(rhs):
    p, q, r = rhs                                         # cofactors along the last row
    return 4 * p + 10 * q + 6 * r


def check(rhs):
    M = ((1, 2, -2), (2, 1, 2), (1, -3, -2))
    x, y = (Fraction(det([[rhs[i] if j == k else M[i][j] for j in range(3)] for i in range(3)]), det(M)) for k in (0, 1))
    return det(((2, 1, -3), (-2, 2, -2), (x + 2 * y, 2 * x + y, x - 3 * y)))
