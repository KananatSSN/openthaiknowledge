"""ข้อ 18 — Squares of side 9.

``check`` adds up the six sides; h is the height."""
from math import gcd
from fractions import Fraction

PARAMS = {'h': 90}
ANSWER = 600
VARIANTS = [{'h': 72}]


def solve(h=90):
    sides = [135, 135, 72, 135 - 81, 63, 81]
    g = gcd(h, *sides)
    return sum(sides) // g * (h // g)


def check(h=90):
    sides = [135, 135, 72, 54, 63, 81]
    g = next(g for g in range(h, 0, -1) if all(x % g == 0 for x in [h, *sides]))
    return sum(Fraction(x * h, g * g) for x in sides)

