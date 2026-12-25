"""ข้อ 43 — only {ค, ง, จ} misses both: 1 − 1/10 = 0.9.

``n`` books, ``k`` chosen. ``check`` lists the choices."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 5, 'k': 3}
ANSWER = Fraction(9, 10)
VARIANTS = [{'k': 2}, {'n': 7}, {'n': 8, 'k': 4}]


def solve(n, k):
    return 1 - Fraction(comb(n - 2, k), comb(n, k))


def check(n, k):
    picks = list(combinations(range(n), k))
    return Fraction(sum(0 in c or 1 in c for c in picks), len(picks))
