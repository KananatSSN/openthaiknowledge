"""ข้อ 55 — det A = −8(k + 1) and det(A − 2I) = −2(k + 6): the product 16(k + 1)(k + 6) is least at k = −7/2, where det A = 20.

``check`` multiplies out A² − 2A and fits the parabola; e is the entry in row 1, column 2."""
from fractions import Fraction

PARAMS = {'e': -5}
ANSWER = 20
VARIANTS = [{'e': -1}]


def solve(e=-5):
    # det A = −8k + e − 3 and det(A − 2I) = −2k + 3e + 3
    k = Fraction(-(-8 * (3 * e + 3) - 2 * (e - 3)), 32)
    return float(-8 * k + e - 3)


def check(e=-5):
    def det(M):
        (a, b, c), (p, q, r), (x, y, z) = M
        return a * (q * z - r * y) - b * (p * z - r * x) + c * (p * y - q * x)

    def matrix(k):
        return [[2, e, -1], [1, k, 1], [-2, 1, -3]]

    def f(k):
        A = matrix(k)
        return det([[sum(A[i][m] * A[m][j] for m in range(3)) - 2 * A[i][j] for j in range(3)] for i in range(3)])
    lo, mid, hi = f(-1), f(0), f(1)
    a, b = Fraction(lo + hi, 2) - mid, Fraction(hi - lo, 2)
    assert a > 0 and f(5) == 25 * a + 5 * b + mid
    return float(det(matrix(-b / (2 * a))))
