"""ข้อ 22 — D₆ is at place 6 of 9, so 5 numbers are below y and 3 above: C(5, 2)·C(3, 2) = 30 of 126, 5/21.

``k`` is the 6. ``check`` puts y in its place and lists the samples."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'k': 6}
ANSWER = Fraction(5, 21)
VARIANTS = [{'k': 5}, {'k': 3}, {'k': 8}]


def solve(k):
    return Fraction(comb(k - 1, 2) * comb(9 - k, 2), comb(9, 5))


def check(k):
    rest = sorted((185, 180, 190, 175, 193, 187, 200, 199))
    y = Fraction(rest[k - 2] + rest[k - 1], 2)
    draws = list(combinations(rest[:k - 1] + [y] + rest[k - 1:], 5))
    return Fraction(sum(sorted(d)[2] == y for d in draws), len(draws))
