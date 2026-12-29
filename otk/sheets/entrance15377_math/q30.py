"""ข้อ 30 — two whole couples and one of the other 8 people: C(6, 2) · 8 out of C(12, 5).

``check`` lists every group of five."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'couples': 6}
ANSWER = F(5, 33)
VARIANTS = [{'couples': 5}, {'couples': 7}]


def solve(couples=6):
    return F(comb(couples, 2) * (2 * couples - 4), comb(2 * couples, 5))


def check(couples=6):
    groups = list(combinations(range(2 * couples), 5))
    return F(sum(5 - len({p // 2 for p in g}) == 2 for g in groups), len(groups))
