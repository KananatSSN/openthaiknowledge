"""ข้อ 18 — 7!/(3! 2! 2!) = 210.

``check`` counts the job lists."""
from itertools import product
from math import factorial

PARAMS = {'jobs': (3, 2, 2)}
ANSWER = 210
VARIANTS = [{'jobs': (4, 2, 1)}, {'jobs': (2, 2, 2)}, {'jobs': (3, 3, 2)}]


def solve(jobs=(3, 2, 2)):
    out = factorial(sum(jobs))
    for j in jobs:
        out //= factorial(j)
    return out


def check(jobs=(3, 2, 2)):
    return sum(all(p.count(k) == j for k, j in enumerate(jobs)) for p in product(range(3), repeat=sum(jobs)))
