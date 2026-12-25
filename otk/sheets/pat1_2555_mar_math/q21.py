"""ข้อ 21 — a and c have the same parity: C(4, 2) + C(3, 2) = 9 of the C(7, 3) = 35 subsets.

A = {1, …, ``n``}. ``check`` lists the subsets."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 7}
ANSWER = Fraction(9, 35)
VARIANTS = [{'n': 5}, {'n': 10}, {'n': 13}]


def solve(n):
    return Fraction(comb((n + 1) // 2, 2) + comb(n // 2, 2), comb(n, 3))


def check(n):
    sets = list(combinations(range(1, n + 1), 3))
    return Fraction(sum(b - a == c - b for a, b, c in sets), len(sets))
