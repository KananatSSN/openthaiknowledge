"""ข้อ 45 — 7 · 6 · 5.

``check`` lists the choices."""
from itertools import permutations
from math import perm

PARAMS = {'n': 7}
ANSWER = 210
VARIANTS = [{'n': 6}]


def solve(n=7):
    return perm(n, 3)


def check(n=7):
    return sum(1 for _ in permutations(range(n), 3))
