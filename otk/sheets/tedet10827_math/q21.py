"""ข้อ 21 — AD = 3 because DE is 6 of 20.

``check`` uses the cross product; f is EF = 4."""
from fractions import Fraction

PARAMS = {'f': 4}
ANSWER = 6
VARIANTS = [{'f': 6}]


def solve(f=4):
    return Fraction(f * Fraction(10 * 6, 20), 2)


def check(f=4):
    # B is the origin; E lies on AC where the line has gone 6 to the right
    y = 10 - Fraction(10, 20) * 6
    A, E, F = (0, 10), (6, y), (6 + f, y)
    return abs((E[0] - A[0]) * (F[1] - A[1]) - (E[1] - A[1]) * (F[0] - A[0])) / 2

