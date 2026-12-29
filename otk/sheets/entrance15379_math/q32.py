"""ข้อ 32 — the way back differs on both stretches: 4/5 · 3/4.

``check`` lists the round trips."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'ab': 4, 'bc': 5}
ANSWER = 0.6
VARIANTS = [{'ab': 3}, {'bc': 2}]


def solve(ab=4, bc=5):
    return F(bc - 1, bc) * F(ab - 1, ab)


def check(ab=4, bc=5):
    trips = list(product(range(ab), range(bc), range(bc), range(ab)))
    return F(sum(a != d and b != c for a, b, c, d in trips), len(trips))
