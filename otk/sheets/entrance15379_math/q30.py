"""ข้อ 30 — 13 · 12 · 11 less 10 · 9 · 8 and 3 · 2 · 1.

``check`` lists the officers and counts the mixed sets."""
from itertools import permutations
from math import perm

PARAMS = {'men': 10, 'women': 3}
ANSWER = 990
VARIANTS = [{'men': 8}, {'women': 4}]


def solve(men=10, women=3):
    return perm(men + women, 3) - perm(men, 3) - perm(women, 3)


def check(men=10, women=3):
    return sum(0 < sum(p < men for p in t) < 3 for t in permutations(range(men + women), 3))
