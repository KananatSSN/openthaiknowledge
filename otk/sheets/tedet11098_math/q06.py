"""ข้อ 6 — 12% is protein and fat, 9% is protein.

``check`` divides the 600 g; c is the 78 percent."""
from fractions import Fraction

PARAMS = {'c': 78}
ANSWER = 54
VARIANTS = [{'c': 70}]


def solve(c=78):
    return Fraction(600 * (90 - c), 100) * Fraction(3, 4)


def check(c=78):
    return next(3 * f for f in range(600) if c * 6 + 60 + 3 * f + f == 600)

