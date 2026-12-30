"""ข้อ 9 — 4x² + 4x − 8 + k = (2x + 1)² for k = 9.

``check`` looks for a double zero; c is the 4 of 2x + 4."""
from fractions import Fraction

PARAMS = {'c': 4}
ANSWER = 9
VARIANTS = [{'c': 6}]


def solve(c=4):
    return ((c - 2) // 2) ** 2 + 2 * c


def check(c=4):
    x = Fraction(1 - Fraction(c, 2), 2)            # half way between the zeros 1 and -c/2
    return -(2 * x - 2) * (2 * x + c)

