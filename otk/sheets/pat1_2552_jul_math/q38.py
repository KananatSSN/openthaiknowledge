"""ข้อ 38 — the height is 1, so the two points of A must be 2 apart: 8 of the 45 pairs, whatever the point of B.

``n`` and ``area`` are the 10 and 1. ``check`` lists all triangles."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 10, 'area': 1}
ANSWER = Fraction(8, 45)
VARIANTS = [{'n': 5}, {'area': 2}, {'area': Fraction(1, 2)}]


def solve(n, area):
    return Fraction(int(n - 2 * area), comb(n, 2))


def check(n, area):
    good = total = 0
    for p, q in combinations(range(1, n + 1), 2):
        for r in range(1, n + 1):
            total += 1
            good += abs((0 - 1) * (q - r) - (0 - 1) * (p - r)) == 2 * area
    return Fraction(good, total)
