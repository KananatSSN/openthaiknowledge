"""ข้อ 24 — 48 km at 60 km/h.

``check`` counts the minutes; c is the length on the map."""
from fractions import Fraction

PARAMS = {'c': 12}
ANSWER = 48
VARIANTS = [{'c': 15}]


def solve(c=12):
    return Fraction(2 * c * 200000, 100 * 1000)


def check(c=12):
    # 60 km/h is 1,000 m a minute
    way, minutes = 2 * c * 2000, 0
    while way > 0:
        way -= 1000
        minutes += 1
    return minutes

