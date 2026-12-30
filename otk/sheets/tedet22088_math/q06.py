"""ข้อ 6 — 50 + 78.5 + 78.5.

``check`` works in hundredths; r is the side of the square."""
from fractions import Fraction

PARAMS = {'r': 50}
ANSWER = 207
VARIANTS = [{'r': 100}]


def solve(r=50):
    return r + 2 * Fraction(314 * r, 200)


def check(r=50):
    quarter = 2 * r * 314 / 4
    small = 2 * (r / 2 * 314 / 2)
    return round((100 * r + quarter + small) / 100, 6)

