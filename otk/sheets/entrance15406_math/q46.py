"""ข้อ 46 — C(10, 3) = 120.

``check`` lists the choices."""
from itertools import combinations
from math import comb

PARAMS = {'k': 3}
ANSWER = 120
VARIANTS = [{'k': 2}]


def solve(k=3):
    return comb(10, k)


def check(k=3):
    return sum(1 for _ in combinations(range(10), k))
