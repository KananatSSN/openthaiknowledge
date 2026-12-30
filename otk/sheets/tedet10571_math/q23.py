"""ข้อ 23 — 2(30 − 4π) + 300 + 40π = 360 + 32π.

``check`` finds the circle from the distances to the sides; h is the 10."""
from fractions import Fraction

PARAMS = {'h': 10}
ANSWER = 392
VARIANTS = [{'h': 8}]


def solve(h=10):
    return 60 + 30 * h + 4 * h - 8


def check(h=10):
    r = next(r for r in (Fraction(i, 10) for i in range(1, 50)) if 5 * r + 12 * r + 13 * r == 5 * 12)
    whole = 5 * 12 + (5 + 12 + 13) * h
    return whole - 2 * r * r + 2 * r * h

