"""ข้อ 26 — Three quarters of the work at 1/4 a minute.

``check`` counts parts of the work; f is the time that Fiona works alone."""
from fractions import Fraction

PARAMS = {'f': 3}
ANSWER = 3
VARIANTS = [{'f': 6}]


def solve(f=3):
    return (1 - Fraction(f, 12)) / (Fraction(1, 6) + Fraction(1, 12))


def check(f=3):
    # 12 parts: Lydia 2 and Fiona 1 a minute
    return next(t for t in range(13) if 3 * t + f == 12)

