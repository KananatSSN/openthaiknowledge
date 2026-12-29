"""ข้อ 26 — 2! ways for the three classes and 3! inside each.

``check`` seats everybody round one person."""
from itertools import permutations
from math import factorial

PARAMS = {'each': 3}
ANSWER = 432
VARIANTS = [{'each': 2}, {'each': 1}]


def solve(each=3):
    return 2 * factorial(each) ** 3


def check(each=3):
    n, count = 3 * each, 0
    for p in permutations(range(1, n)):
        k = [0] + [x // each for x in p]
        count += sum(k[i] != k[i - 1] for i in range(n)) == 3
    return count
