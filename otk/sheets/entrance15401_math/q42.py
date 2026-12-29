"""ข้อ 42 — 1 − C(4, 3)/C(9, 3) = 1 − 4/84 = 20/21.

``check`` lists the draws."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'white': 4, 'red': 5}
ANSWER = F(20, 21)
VARIANTS = [{'white': 5, 'red': 4}]


def solve(white=4, red=5):
    return 1 - F(comb(white, 3), comb(white + red, 3))


def check(white=4, red=5):
    v = [sum(b < white for b in c) <= 2 for c in combinations(range(white + red), 3)]
    return F(sum(v), len(v))
