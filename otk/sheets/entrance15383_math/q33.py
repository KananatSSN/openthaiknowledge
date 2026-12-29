"""ข้อ 33 — 1 − C(7, 2)/C(10, 2) = 24/45.

``check`` lists the pairs."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'orange': 3}
ANSWER = F(8, 15)
VARIANTS = [{'orange': 4}, {'orange': 2}]


def solve(orange=3):
    return 1 - F(comb(10 - orange, 2), 45)


def check(orange=3):
    pairs = list(combinations(range(10), 2))
    return F(sum(min(p) < orange for p in pairs), len(pairs))
