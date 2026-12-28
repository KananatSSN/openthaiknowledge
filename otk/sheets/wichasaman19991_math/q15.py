"""ข้อ 15 — 70% of 50 is 35 and 60% of 40 is 24, so the difference is 11 students.

``check`` counts from the mangrove shares (30% and 40%) instead."""
from fractions import Fraction

PARAMS = {'n1': 50, 'n2': 40, 'museum1': 70, 'museum2': 60}
ANSWER = 11
VARIANTS = [{'n1': 40}, {'museum2': 45}, {'n1': 60, 'n2': 50, 'museum1': 80}]


def solve(n1=50, n2=40, museum1=70, museum2=60):
    return Fraction(n1 * museum1 - n2 * museum2, 100)


def check(n1=50, n2=40, museum1=70, museum2=60):
    forest1, forest2 = Fraction(n1 * (100 - museum1), 100), Fraction(n2 * (100 - museum2), 100)
    return (n1 - forest1) - (n2 - forest2)
