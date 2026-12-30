"""ข้อ 10 — Four values are fixed and the other five elements are permuted: 5! = 120.

``check`` lists the permutations; n is the size of A."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 9}
ANSWER = 120
VARIANTS = [{'n': 8}]


def solve(n=9):
    return factorial(n - 4)


def check(n=9):
    return sum(p[1] == 2 and p[2] == 3 and p[4] == 5 and p[5] == 6 for p in permutations(range(1, n + 1)))
