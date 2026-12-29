"""ข้อ 31 — either way มานะ is chosen, so the chance is 3/10.

``check`` lists the teams of both kinds."""
from fractions import Fraction as F
from itertools import combinations

PARAMS = {'n': 10, 'k': 3}
ANSWER = 0.3
VARIANTS = [{'k': 4}, {'n': 8}]


def solve(n=10, k=3):
    return F(k, n)


def check(n=10, k=3):
    teams = list(combinations(range(n), k))     # 0 is มานะ, 1 is วิริยะ
    return F(sum((0 in t and 1 not in t) or (0 in t and 1 in t) for t in teams), len(teams))
