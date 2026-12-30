"""ข้อ 5 — Squaring gives (x + y + 2√xy)/(x + y − 2√xy) = 14/2.

``check`` solves for x and y; s is the sum 8."""
from fractions import Fraction
from math import sqrt

PARAMS = {'s': 8}
ANSWER = 7
VARIANTS = [{'s': 10}]


def solve(s=8):
    return Fraction(s + 6, s - 6)


def check(s=8):
    x = (s + sqrt(s * s - 36)) / 2
    y = s - x
    return round(((sqrt(x) + sqrt(y)) / (sqrt(x) - sqrt(y))) ** 2, 9)

