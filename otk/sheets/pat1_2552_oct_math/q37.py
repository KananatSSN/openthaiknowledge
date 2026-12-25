"""ข้อ 37 — DF⃗ = −¼(AB⃗ + BC⃗) + AB⃗ + ⅓BC⃗ = ¾AB⃗ + (1/12)BC⃗, so a/b = 9.

``d`` and ``f`` are the ¼ and ⅓. ``check`` uses coordinates."""
from fractions import Fraction

PARAMS = {'d': Fraction(1, 4), 'f': Fraction(1, 3)}
ANSWER = 9
VARIANTS = [{'d': Fraction(1, 2)}, {'f': Fraction(1, 2)}, {'d': Fraction(2, 5), 'f': Fraction(3, 4)}]


def solve(d, f):
    return (1 - d) / (f - d)


def check(d, f):
    B, C = (5, 1), (2, 4)                                 # A is the origin
    BC = (C[0] - B[0], C[1] - B[1])
    x, y = B[0] + f * BC[0] - d * C[0], B[1] + f * BC[1] - d * C[1]
    # by Cramer's rule a = [DF, BC]/w and b = [AB, DF]/w
    return (x * BC[1] - y * BC[0]) / (B[0] * y - B[1] * x)
