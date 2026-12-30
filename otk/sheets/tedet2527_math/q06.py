"""ข้อ 6 — −19/4 ÷ (−19/16).

``check`` works in sixteenths; n is the 5."""
from fractions import Fraction

PARAMS = {'n': 5}
ANSWER = 4
VARIANTS = [{'n': 6}]


def solve(n=5):
    return Fraction(-19, 4) / (Fraction(-1, 2) ** 4 + n * (Fraction(3, 4) - 1))


def check(n=5):
    top = -(4 * 16 + 12)                         # sixteenths
    bottom = 1 + n * (12 - 16)
    return Fraction(top, bottom)

