"""ข้อ 30 — C = 1/(1 · 2) + … + 1/(9 · 10) = 9/10.

``check`` runs the steps; n is the 9."""
from fractions import Fraction

PARAMS = {'n': 9}
ANSWER = 189
VARIANTS = [{'n': 6}]


def solve(n=9):
    return 210 * (1 - Fraction(1, n + 1))


def check(n=9):
    A, C = 0, Fraction(0)
    while A != n:
        A += 1
        B = A * (A + 1)
        C += Fraction(1, B)
    return 210 * C
