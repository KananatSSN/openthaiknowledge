"""ข้อ 14 — 8 odd and 7 even numbers: C(8, 3)·C(7, 7) + C(8, 4)·C(7, 6) = 56 + 490.

``check`` lists the choices of 10 items."""
from itertools import combinations
from math import comb

PARAMS = {'most': 4}
ANSWER = 546
VARIANTS = [{'most': 5}]


def solve(most=4):
    return sum(comb(8, k) * comb(7, 10 - k) for k in range(3, most + 1))


def check(most=4):
    return sum(sum(i % 2 for i in c) <= most for c in combinations(range(1, 16), 10))
