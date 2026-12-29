"""ข้อ 32 — 1 − C(8, 3)/C(10, 3) = 64/120.

``check`` lists the hands."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'sour': 2, 'draw': 3}
ANSWER = F(8, 15)
VARIANTS = [{'sour': 3}, {'draw': 2}]


def solve(sour=2, draw=3):
    return 1 - F(comb(10 - sour, draw), comb(10, draw))


def check(sour=2, draw=3):
    hands = list(combinations(range(10), draw))
    return F(sum(min(h) < sour for h in hands), len(hands))
