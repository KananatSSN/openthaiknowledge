"""ข้อ 27 — 1 − C(8, 5)/C(12, 5) = 1 − 56/792.

``check`` lists the groups."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'left': 4}
ANSWER = F(92, 99)
VARIANTS = [{'left': 3}, {'left': 2}]


def solve(left=4):
    return 1 - F(comb(12 - left, 5), comb(12, 5))


def check(left=4):
    groups = list(combinations(range(12), 5))
    return F(sum(min(g) < left for g in groups), len(groups))
