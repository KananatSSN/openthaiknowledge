"""ข้อ 9 — det(B⁻¹A) = det A / det B = 3x/(−2) = −6, so x = 4.

``check`` writes out B⁻¹A for each whole x."""
from fractions import Fraction

PARAMS = {'det': -6, 'd': 3, 'b': -2}
ANSWER = 4
VARIANTS = [{'det': -9}, {'d': 6}, {'b': -4}]


def solve(det=-6, d=3, b=-2):
    return Fraction(det * b, d)


def check(det=-6, d=3, b=-2):
    for x in range(-60, 61):
        inv = [[Fraction(1, b), 0], [Fraction(-x, b), 1]]
        A = [[x, -1], [0, d]]
        m = [[sum(inv[i][k] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        if m[0][0] * m[1][1] - m[0][1] * m[1][0] == det:
            return x
