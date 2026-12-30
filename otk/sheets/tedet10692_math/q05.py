"""ข้อ 5 — 320 − 60 − 60 − 64.

``check`` uses the cross product; a is the 6 cm."""
from fractions import Fraction

PARAMS = {'a': 6}
ANSWER = 136
VARIANTS = [{'a': 4}]


def solve(a=6):
    return 20 * 16 - Fraction(20 * a + 12 * (16 - a) + 8 * 16, 2)


def check(a=6):
    P, D, R = (0, 16 - a), (20, 16), (12, 0)     # B is the origin
    return Fraction(abs((D[0] - P[0]) * (R[1] - P[1]) - (D[1] - P[1]) * (R[0] - P[0])), 2)

