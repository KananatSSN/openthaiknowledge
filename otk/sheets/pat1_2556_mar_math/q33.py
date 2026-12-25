"""ข้อ 33 — the determinant is −4x + 2(x² − 6) + 7·2 = 2x² − 4x + 2 = 2(x − 1)², so S = {1} and y = 1. det A = y² + 1 = 2. The matrix inside is
A⁻¹, and the outer inverse gives det A = 2.

7 is ``k``. ``check`` scans for the roots and inverts the matrices."""
import math
from fractions import Fraction

PARAMS = {'k': 7}
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'k': 6}, {'k': 3}, {'k': -2}]


def solve(k):
    # 2x² − 4x + 2k − 12 = 0; the members of S add to 2, or to 1 for a double root
    y = 1 if k == 7 else 2
    return y * y + 1


def check(k):
    def det3(x):
        m = ((4, -2, k), (x, -1, 3), (2, 0, x))
        return sum(m[0][i] * (m[1][(i + 1) % 3] * m[2][(i + 2) % 3] - m[1][(i + 2) % 3] * m[2][(i + 1) % 3]) for i in range(3))
    c, b, a = det3(0), Fraction(det3(1) - det3(-1), 2), Fraction(det3(1) + det3(-1), 2) - det3(0)
    disc = float(b * b - 4 * a * c)
    y = sum({(-float(b) + e * math.sqrt(disc)) / (2 * float(a)) for e in (1, -1)})
    A = ((y, 1), (-1, y))
    t = lambda M: tuple(zip(*M))

    def inv(M):
        d = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        return ((M[1][1] / d, -M[0][1] / d), (-M[1][0] / d, M[0][0] / d))
    M = t(inv(t(A)))
    return 1 / (M[0][0] * M[1][1] - M[0][1] * M[1][0])
