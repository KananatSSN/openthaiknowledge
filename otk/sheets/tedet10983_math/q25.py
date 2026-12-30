"""ข้อ 25 — Pieces a and d together.

``check`` finds sides that fit; a and d are the perimeters of a and d in tenths, with b and c the others."""
from fractions import Fraction

PARAMS = {'a': 1584, 'b': 1992, 'c': 1728, 'd': 2136}
ANSWER = 372
VARIANTS = [{'a': 1684, 'b': 1992, 'c': 1828, 'd': 2136}]


def solve(a=1584, b=1992, c=1728, d=2136):
    assert a + d == b + c
    return Fraction(a + d, 10)


def check(a=1584, b=1992, c=1728, d=2136):
    # upper height h, lower height k, widths v and w: choose h freely
    h = 200
    v, w = a // 2 - h, b // 2 - h
    k = c // 2 - v
    assert 2 * (k + w) == d and min(v, w, k) > 0
    return 2 * (h + k + v + w) / 10

