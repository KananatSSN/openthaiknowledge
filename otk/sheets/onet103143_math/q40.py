"""ข้อ 40 — The couple counts as one: 5! orders, times 2 inside the pair, is 240.

``check`` lists the orders of six people."""
from itertools import permutations
from math import factorial

PARAMS = {'people': 6}
ANSWER = 240
VARIANTS = [{'people': 5}, {'people': 7}]


def solve(people=6):
    return 2 * factorial(people - 1)


def check(people=6):
    return sum(abs(p.index(0) - p.index(1)) == 1 for p in permutations(range(people)))
