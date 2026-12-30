"""ข้อ 21 — 15% of 840.

``check`` fills in the table of four groups; n is the number of families."""
from fractions import Fraction

PARAMS = {'n': 840}
ANSWER = 126
VARIANTS = [{'n': 800}]


def solve(n=840):
    both = Fraction(360 - 234, 360)
    return n * (1 - (Fraction(65, 100) + Fraction(55, 100) - both))


def check(n=840):
    both = n * 126 // 360
    only_bike = n * 65 // 100 - both
    only_car = n * 55 // 100 - both
    return n - both - only_bike - only_car

