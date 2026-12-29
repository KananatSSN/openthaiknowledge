"""ข้อ 3 — the middle is (−1, 3) and the slope 4: y = 4x + 7.

``check`` finds the point of the Y axis equally far from A and B."""
from fractions import Fraction as F

PARAMS = {'A': (-5, 4), 'B': (3, 2)}
ANSWER = 7
VARIANTS = [{'B': (3, 0)}, {'A': (-3, 6)}]


def solve(A=(-5, 4), B=(3, 2)):
    m = F(A[0] + B[0], 2), F(A[1] + B[1], 2)
    return m[1] + m[0] * F(B[0] - A[0], B[1] - A[1])


def check(A=(-5, 4), B=(3, 2)):
    return next(F(k, 12) for k in range(-1200, 1201)
                if A[0] ** 2 + (A[1] - F(k, 12)) ** 2 == B[0] ** 2 + (B[1] - F(k, 12)) ** 2)
