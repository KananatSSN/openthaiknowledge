"""ข้อ 50 — 7 · 3/C(10, 2) = 7/15.

``check`` lists the pairs."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'men': 7}
ANSWER = F(7, 15)
VARIANTS = [{'men': 6}]


def solve(men=7):
    return F(men * (10 - men), comb(10, 2))


def check(men=7):
    v = [(a < men) != (b < men) for a, b in combinations(range(10), 2)]
    return F(sum(v), len(v))
