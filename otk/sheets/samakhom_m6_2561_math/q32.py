"""ข้อ 32 — drawing all 10 tickets always takes neighbours such as 1 and 2, so the chance is 0.

The number of tickets drawn is probably a misprint. ``n`` and ``k`` are the 10 and 10. ``check`` lists the draws."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 10, 'k': 10}
ANSWER = 0
VARIANTS = [{'k': 3}, {'k': 5}, {'k': 2}]


def solve(n, k):
    return Fraction(comb(n - k + 1, k), comb(n, k))


def check(n, k):
    good = [all(b - a >= 2 for a, b in zip(c, c[1:])) for c in combinations(range(1, n + 1), k)]
    return Fraction(sum(good), len(good))
