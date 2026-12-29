"""ข้อ 27 — (4 · 2 + 1)/15.

``check`` lists the committees."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'boys': 4, 'girls': 2}
ANSWER = F(9, 15)
VARIANTS = [{'girls': 3}, {'boys': 5}]


def solve(boys=4, girls=2):
    return F(comb(boys, 3) * girls + comb(boys, 4), comb(boys + girls, 4))


def check(boys=4, girls=2):
    groups = list(combinations('b' * boys + 'g' * girls, 4))
    return F(sum(g.count('b') >= 3 for g in groups), len(groups))
