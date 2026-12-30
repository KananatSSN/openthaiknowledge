"""ข้อ 19 — a = 3 and b = 2 − √2: 7/(4 − √2) + 7/(4 + √2) = 4.

``check`` computes with decimals; m is the 7."""
from fractions import Fraction
from math import floor, sqrt

PARAMS = {'m': 7}
ANSWER = 4
VARIANTS = [{'m': 21}]


def solve(m=7):
    return Fraction(m * 8, 16 - 2)


def check(m=7):
    x = 5 - sqrt(2)
    a = floor(x)
    b = x - a
    return round(m / (b + 2) + m / (2 * a - b), 9)

