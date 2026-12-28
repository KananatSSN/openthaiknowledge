"""ข้อ 70 — Over the common denominator the numerator is a[(y − z) − (x − z) + (x − y)] = 0.

``check`` adds the three fractions at the sample values."""
from fractions import Fraction

PARAMS = {'a': 3, 'x': 1, 'y': 4, 'z': 9}
ANSWER = 0
VARIANTS = [{'a': -7}, {'x': 6}, {'y': -2, 'z': 5}]


def solve(a=3, x=1, y=4, z=9):
    return Fraction(a * ((y - z) - (x - z) + (x - y)), (x - y) * (y - z) * (x - z))


def check(a=3, x=1, y=4, z=9):
    return (Fraction(a, (x - y) * (x - z)) + Fraction(a, (y - x) * (y - z)) + Fraction(a, (z - x) * (z - y)))
