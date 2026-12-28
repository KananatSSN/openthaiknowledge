"""ข้อ 49 — The lines meet the x-axis at −5 and 2 and each other at (−2, 3), so the area is ½·7·3 = 21/2.

y = c + x and 3x + 4y = d. ``check`` uses the shoelace formula."""
from fractions import Fraction

PARAMS = {'c': 5, 'd': 6}
ANSWER = Fraction(21, 2)
VARIANTS = [{'c': 12}, {'d': 27}, {'c': 3, 'd': 5}]


def solve(c=5, d=6):
    return Fraction(3 * c + d, 3) * Fraction(3 * c + d, 7) / 2


def check(c=5, d=6):
    x = Fraction(d - 4 * c, 7)
    P = [(Fraction(-c), 0), (Fraction(d, 3), 0), (x, c + x)]
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
