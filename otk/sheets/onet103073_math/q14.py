"""ข้อ 14 — −2 and 4 lie at equal distances from the axis x = −a, so −a = 1.

``check`` solves (p + a)² = (q + a)² by trying values."""
from fractions import Fraction

PARAMS = {'p': -2, 'q': 4}
ANSWER = -1
VARIANTS = [{'q': 8}, {'p': -5}, {'p': 1, 'q': 2}]


def solve(p=-2, q=4):
    return Fraction(-(p + q), 2)


def check(p=-2, q=4):
    a, = [Fraction(n, 2) for n in range(-60, 61) if (p + Fraction(n, 2)) ** 2 == (q + Fraction(n, 2)) ** 2]
    return a
