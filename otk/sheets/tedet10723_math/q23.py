"""ข้อ 23 — APQ is 3/4 of 3/4 of the triangle: 36 · 16/9.

``check`` uses coordinates; s is the 36."""
from fractions import Fraction

PARAMS = {'s': 36}
ANSWER = 64
VARIANTS = [{'s': 27}]


def solve(s=36):
    return Fraction(16 * s, 9)


def check(s=36):
    A, C = (1, 4), (8, 0)
    P = (2, 0)
    M = (Fraction(3 * C[0] + A[0], 4), Fraction(3 * C[1] + A[1], 4))
    part = abs((P[0] - A[0]) * (M[1] - A[1]) - (M[0] - A[0]) * (P[1] - A[1]))
    return s * 32 / part

