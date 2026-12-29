"""ข้อ 26 — blue with white and red on its two sides is one block (2 ways) among 4 others: 4! · 2.

``check`` seats the others round the blue one."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 7}
ANSWER = 48
VARIANTS = [{'n': 6}, {'n': 8}]


def solve(n=7):
    return 2 * factorial(n - 3)


def check(n=7):
    return sum({p[0], p[-1]} == {1, 2} for p in permutations(range(1, n)))
