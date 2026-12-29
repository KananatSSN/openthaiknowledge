"""ข้อ 21 — A = [[1, 2], [−1, −1]] has determinant 1, so the entry is −2.

``check`` solves for the second column of the inverse among whole numbers."""
from fractions import Fraction as F

PARAMS = {'M': ((2, 2), (-1, 0))}
ANSWER = -2
VARIANTS = [{'M': ((2, 1), (-1, 1))}, {'M': ((2, 3), (0, 2))}]


def solve(M=((2, 2), (-1, 0))):
    a, b, c, d = M[0][0] - 1, M[0][1], M[1][0], M[1][1] - 1
    return F(-b, a * d - b * c)


def check(M=((2, 2), (-1, 0))):
    out, = [x for x in range(-20, 21) for y in range(-20, 21)
            if (M[0][0] - 1) * x + M[0][1] * y == 0 and M[1][0] * x + (M[1][1] - 1) * y == 1]
    return out
