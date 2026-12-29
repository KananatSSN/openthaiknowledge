"""ข้อ 7 — all draws less those with four different colours: 4⁴ − 4!.

``check`` lists the draws."""
from itertools import product
from math import perm

PARAMS = {'colours': 4, 'draws': 4}
ANSWER = 232
VARIANTS = [{'draws': 3}, {'colours': 5}]


def solve(colours=4, draws=4):
    return colours ** draws - perm(colours, draws)


def check(colours=4, draws=4):
    return sum(max(d.count(c) for c in d) >= 2 for d in product(range(colours), repeat=draws))
