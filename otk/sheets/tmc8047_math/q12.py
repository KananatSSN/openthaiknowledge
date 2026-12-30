"""ข้อ 12 — Luxury goods and furniture fill half the circle; with the rent of 20% that is 70% = 7/10.

``check`` adds the parts; rent and furniture are the percentages."""
from fractions import Fraction

PARAMS = {'rent': 20, 'furniture': 15}
ANSWER = Fraction(7, 10)
VARIANTS = [{'rent': 10, 'furniture': 15}]


def solve(rent=20, furniture=15):
    return Fraction(1, 2) + Fraction(rent, 100)


def check(rent=20, furniture=15):
    luxury_angle = 180 - furniture * 18 // 5
    return Fraction(luxury_angle * 5 + furniture * 18 + rent * 18, 1800)

