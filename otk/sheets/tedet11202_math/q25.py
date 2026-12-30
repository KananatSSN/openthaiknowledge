"""ข้อ 25 — 30 of 75.

``check`` counts people; n is the share of the noise."""
from fractions import Fraction

PARAMS = {'n': 25}
ANSWER = 40
VARIANTS = [{'n': 40}]


def solve(n=25):
    return Fraction(30, 100 - n) * 100


def check(n=25):
    against = 2000
    stay = against - against * n // 100
    return 600 / stay * 100

