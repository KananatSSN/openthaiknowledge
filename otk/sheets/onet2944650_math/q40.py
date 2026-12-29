"""ข้อ 40 — The other three names follow in 3! = 6 orders.

``check`` lists the orders."""
from itertools import permutations
from math import factorial

PARAMS = {'names': 4}
ANSWER = 6
VARIANTS = [{'names': 5}]


def solve(names=4):
    return factorial(names - 1)


def check(names=4):
    return sum(p[0] == 2 for p in permutations(range(names)))
