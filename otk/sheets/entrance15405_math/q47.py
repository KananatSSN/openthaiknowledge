"""ข้อ 47 — 6 · 5 · 4 · 3.

``check`` lists the results."""
from itertools import permutations
from math import perm

PARAMS = {'n': 6}
ANSWER = 360
VARIANTS = [{'n': 5}]


def solve(n=6):
    return perm(n, 4)


def check(n=6):
    return sum(1 for _ in permutations(range(n), 4))
