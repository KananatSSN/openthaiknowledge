"""ข้อ 7 — 4! = 24.

``check`` lists the orders; n is the number of runners."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 4}
ANSWER = 24
VARIANTS = [{'n': 5}]


def solve(n=4):
    return factorial(n)


def check(n=4):
    return sum(1 for _ in permutations(range(n)))

