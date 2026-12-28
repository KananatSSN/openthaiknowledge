"""ข้อ 8 — 20(x + 2/5)(x − 3/4) = 20x² − 7x − 6, so 2b − c = −14 + 6 = −8.

Roots r and s. ``check`` solves the two linear equations from the roots."""
from fractions import Fraction

PARAMS = {'r': Fraction(-2, 5), 's': Fraction(3, 4)}
ANSWER = -8
VARIANTS = [{'r': Fraction(1, 2)}, {'s': Fraction(-1, 4)}, {'r': Fraction(3, 5), 's': Fraction(2)}]


def solve(r=Fraction(-2, 5), s=Fraction(3, 4)):
    return 2 * (-20 * (r + s)) - 20 * r * s


def check(r=Fraction(-2, 5), s=Fraction(3, 4)):
    b = (20 * s * s - 20 * r * r) / (r - s)
    c = -20 * r * r - b * r
    return 2 * b - c
