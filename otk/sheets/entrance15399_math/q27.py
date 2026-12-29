"""ข้อ 27 — C = (2A + I)B⁻¹, so det C = (21 − 8a)/(−3) = 1 and a = 3.

``check`` works out C for two values of a; det C is linear in a."""
from fractions import Fraction as F

PARAMS = {'d': 1}                               # det C
ANSWER = 3
VARIANTS = [{'d': 5}]


def solve(d=1):
    return (21 + 3 * d) / 8


def check(d=1):
    def det(a):
        A, B = ((1, 2), (a, 3)), ((-1, 1), (2, 1))
        q = B[0][0] * B[1][1] - B[0][1] * B[1][0]
        R = ((F(B[1][1], q), F(-B[0][1], q)), (F(-B[1][0], q), F(B[0][0], q)))
        C = [[2 * sum(A[i][k] * R[k][j] for k in range(2)) + R[i][j] for j in range(2)] for i in range(2)]
        return C[0][0] * C[1][1] - C[0][1] * C[1][0]
    p, q = det(0), det(1)
    return float((d - p) / (q - p))
