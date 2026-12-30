"""ข้อ 9 — 135 − 55.

``check`` adds the four corners and the triangle; b is the 16 cm."""
from fractions import Fraction

PARAMS = {'b': 16}
ANSWER = 80
VARIANTS = [{'b': 21}]


def solve(b=16):
    return Fraction(11 + b, 2) * 10 - Fraction(11 * 10, 2)


def check(b=16):
    corner = Fraction(11, 2) * Fraction(10, 2) / 2
    return 4 * corner + Fraction((b - 11) * 10, 2)

