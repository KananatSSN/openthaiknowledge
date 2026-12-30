"""ข้อ 108 — Any three cards can be handed out in decreasing order in one way: C(6, 3) = 20.

``check`` lists the draws; n is the number of cards."""
from itertools import permutations
from math import comb

PARAMS = {'n': 6}
ANSWER = 20
VARIANTS = [{'n': 8}]


def solve(n=6):
    return comb(n, 3)


def check(n=6):
    return sum(a > b > c for a, b, c in permutations(range(1, n + 1), 3))
