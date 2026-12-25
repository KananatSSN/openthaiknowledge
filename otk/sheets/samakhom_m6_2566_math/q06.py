"""ข้อ 6 — three days with gaps between them: C(5, 3) of C(7, 3) choices, 10/35 = 2/7.

``k`` and ``n`` are the 3 subjects and 7 days. ``check`` lists the timetables."""
from fractions import Fraction
from itertools import permutations
from math import comb

PARAMS = {'k': 3, 'n': 7}
ANSWER = Fraction(2, 7)
VARIANTS = [{'k': 2}, {'n': 5}, {'k': 4, 'n': 8}]


def solve(k, n):
    return Fraction(comb(n - k + 1, k), comb(n, k))


def check(k, n):
    good = [all(abs(a - b) > 1 for i, a in enumerate(p) for b in p[:i]) for p in permutations(range(n), k)]
    return Fraction(sum(good), len(good))
