"""ข้อ 37 — 1 − C(6, 4)·2⁴/C(12, 4) = 1 − 240/495 = 17/33, which is not listed.

``check`` lists the draws."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'draws': 4}
ANSWER = F(17, 33)
VARIANTS = [{'draws': 2}, {'draws': 3}]


def solve(draws=4):
    return 1 - F(comb(6, draws) * 2 ** draws, comb(12, draws))


def check(draws=4):
    v = [len({s // 2 for s in c}) < draws for c in combinations(range(12), draws)]
    return F(sum(v), len(v))
