"""ข้อ 4 — det(2A) = 4(x³ − 1) = 28 gives x = 2; det B = (x − 1)² + x² = 5, so det(AB⁻¹) = 7/5.

``check`` multiplies A by the inverse of B."""
from fractions import Fraction

PARAMS = {'d': 28}
ANSWER = 1.4
VARIANTS = [{'d': 104}, {'d': -8}]


def root(d):
    return next(x for x in range(-20, 21) if 4 * (x ** 3 - 1) == d)


def solve(d=28):
    x = root(d)
    return (x ** 3 - 1) / ((x - 1) ** 2 + x * x)


def check(d=28):
    x = root(d)
    A, B = ((x * x, 1), (1, x)), ((x - 1, -x), (x, x - 1))
    k = Fraction(1, B[0][0] * B[1][1] - B[0][1] * B[1][0])
    inv = ((k * B[1][1], -k * B[0][1]), (-k * B[1][0], k * B[0][0]))
    M = [[sum(A[i][j] * inv[j][c] for j in range(2)) for c in range(2)] for i in range(2)]
    return float(M[0][0] * M[1][1] - M[0][1] * M[1][0])
