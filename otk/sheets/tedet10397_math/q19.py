"""ข้อ 19 — 2,800 and 3,500 ml.

``check`` pours; u is the water used."""
from fractions import Fraction

PARAMS = {'u': 1200}
ANSWER = 350
VARIANTS = [{'u': 1400}]


def solve(u=1200):
    return Fraction(3500 - (4000 - u), 2)


def check(u=1200):
    a, b, given = 4000 - u, 3500, 0
    while a < b:
        a, b, given = a + 10, b - 10, given + 10
    return given if a == b else None

