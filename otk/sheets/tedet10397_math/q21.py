"""ข้อ 21 — 20,400 won.

``check`` changes every kind; n lists the numbers of notes and coins."""
from fractions import Fraction

PARAMS = {'n': (2, 7, 6, 4)}
ANSWER = 612
VARIANTS = [{'n': (2, 7, 8, 4)}]


def solve(n=(2, 7, 6, 4)):
    return Fraction(3 * sum(a * b for a, b in zip(n, (5000, 1000, 500, 100))), 100)


def check(n=(2, 7, 6, 4)):
    baht = 0
    for a, b in zip(n, (150, 30, 15, 3)):
        baht += a * b
    return baht

