"""ข้อ 16 — 3 gifts for 3 children: 3! = 6.

``check`` lists the ways; n is the 3."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 3}
ANSWER = 6
VARIANTS = [{'n': 4}]


def solve(n=3):
    return factorial(n)


def check(n=3):
    return sum(1 for _ in permutations(range(n)))

