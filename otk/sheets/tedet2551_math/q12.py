"""ข้อ 12 — The small square is half the large one.

``check`` takes the circle with coordinates; s is the 144."""
from fractions import Fraction
from math import sqrt

PARAMS = {'s': 144}
ANSWER = 72
VARIANTS = [{'s': 100}]


def solve(s=144):
    return Fraction(s, 2)


def check(s=144):
    r = sqrt(s) / 2
    p = [r * (1 + 1j) / sqrt(2) * 1j ** k for k in range(4)]
    return round(abs(p[1] - p[0]) ** 2, 9)

