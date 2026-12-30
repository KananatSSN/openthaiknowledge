"""ข้อ 28 — With G on BC and DG parallel to AE: DG = 12 and AE = 24, so AF = 18.

``check`` uses coordinates; e is the 6."""
from fractions import Fraction

PARAMS = {'e': 6}
ANSWER = 18
VARIANTS = [{'e': 5}]


def solve(e=6):
    return 3 * e


def check(e=6):
    A, B, C = (3, 8), (0, 0), (10, 0)
    D = (Fraction(A[0], 2), Fraction(A[1], 2))
    F = ((D[0] + C[0]) / 2, D[1] / 2)
    return e * (A[1] - F[1]) / F[1] + B[1]

