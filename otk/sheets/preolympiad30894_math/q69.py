"""ข้อ 69 — △DEF is ½·(1/5)·(1/5) of the parallelogram, so the quotient is 50.

DE : EC = 1 : m and DF : FA = 1 : n. ``check`` uses coordinates."""
from fractions import Fraction

PARAMS = {'m': 4, 'n': 4}
ANSWER = 50
VARIANTS = [{'m': 2}, {'n': 1}, {'m': 3, 'n': 5}]


def solve(m=4, n=4):
    return 2 * (m + 1) * (n + 1)


def check(m=4, n=4):
    C, A = (12, 0), (5, 9)                       # D at the origin
    E = (Fraction(C[0], m + 1), Fraction(C[1], m + 1))
    F = (Fraction(A[0], n + 1), Fraction(A[1], n + 1))
    return Fraction(C[0] * A[1] - C[1] * A[0]) / ((E[0] * F[1] - E[1] * F[0]) / 2)
