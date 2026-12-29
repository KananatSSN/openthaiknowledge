"""ข้อ 33 — Both of the couple: C(10, 2) = 45; neither: C(10, 4) = 210.

``check`` lists the committees."""
from itertools import combinations
from math import comb

PARAMS = {'n': 12}
ANSWER = 255
VARIANTS = [{'n': 10}]


def solve(n=12):
    return comb(n - 2, 2) + comb(n - 2, 4)


def check(n=12):
    return sum((0 in c) == (1 in c) for c in combinations(range(n), 4))
