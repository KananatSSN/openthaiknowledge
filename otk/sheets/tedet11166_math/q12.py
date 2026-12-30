"""ข้อ 12 — 1.5 mm in ten years.

``check`` goes on in steps of ten years; d is the distance in tenths of a millimetre."""
from fractions import Fraction

PARAMS = {'d': 150}
ANSWER = 100
VARIANTS = [{'d': 180}]


def solve(d=150):
    return d / Fraction(5 + 10, 10)


def check(d=150):
    years = 0
    while d > 0:
        d -= 5 + 10
        years += 10
    return years

