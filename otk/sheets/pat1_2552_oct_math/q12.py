"""ข้อ 12 — the determinant of the matrix is 6x, so 8/(6x) = 1/(x − 1) and x = 4.

2 is ``k``. ``check`` inverts the matrix for two values of x; 1/det(kM⁻¹) − (x − 1) is linear in x."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 4
VARIANTS = [{'k': 1}, {'k': 3}, {'k': -2}]


def solve(k):
    return Fraction(k ** 3, k ** 3 - 6)


def check(k):
    def inverse(M):
        n = len(M)
        R = [[Fraction(v) for v in row] + [Fraction(i == j) for j in range(n)] for i, row in enumerate(M)]
        for c in range(n):
            p = next(i for i in range(c, n) if R[i][c])
            R[c], R[p] = R[p], R[c]
            R[c] = [v / R[c][c] for v in R[c]]
            R = [r if i == c else [u - r[c] * v for u, v in zip(r, R[c])] for i, r in enumerate(R)]
        return [r[n:] for r in R]

    def gap(x):
        (a, b, c), (d, e, f), (g, h, i) = [[k * v for v in r] for r in inverse(((0, x, 0), (0, 2, 2), (3, 1, 5)))]
        return 1 / (a * e * i + b * f * g + c * d * h - c * e * g - b * d * i - a * f * h) - (x - 1)
    u, v = gap(1), gap(2)
    return 1 - u / (v - u)
