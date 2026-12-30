"""ข้อ 15 — Twice the radius and 8 cm are 34 cm.

``check`` uses the middle of the large circle; d is the side of the square."""
from fractions import Fraction

PARAMS = {'d': 34}
ANSWER = 13
VARIANTS = [{'d': 36}]


def solve(d=34):
    return Fraction(d - 8, 2)


def check(d=34):
    # on the diameter: ends 0 and d, centres r and d − 8, and the second centre at distance r from the first
    return next(r for r in range(1, d) if d - 8 - r == r)

