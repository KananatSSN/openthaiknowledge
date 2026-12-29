"""ข้อ 20 — C(8, 3) · C(5, 4) = 56 · 5 = 280.

``check`` counts where each fruit goes."""
from itertools import product
from math import comb

PARAMS = {'fruit': 8, 'first': 3, 'second': 4}
ANSWER = 280
VARIANTS = [{'fruit': 7}, {'second': 2}, {'fruit': 9, 'first': 2}]


def solve(fruit=8, first=3, second=4):
    return comb(fruit, first) * comb(fruit - first, second)


def check(fruit=8, first=3, second=4):
    return sum(p.count(1) == first and p.count(2) == second for p in product((0, 1, 2), repeat=fruit))
