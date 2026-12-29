"""ข้อ 6 — six pairs add to less than 7, each in two orders, and the other five digits go in 5! ways.

``check`` lists all the arrangements."""
from itertools import combinations, permutations
from math import factorial

PARAMS = {'n': 7, 'limit': 7}
ANSWER = 1440
VARIANTS = [{'limit': 6}, {'limit': 9}]


def solve(n=7, limit=7):
    return 2 * factorial(n - 2) * sum(a + b < limit for a, b in combinations(range(1, n + 1), 2))


def check(n=7, limit=7):
    return sum(p[-1] + p[-2] < limit for p in permutations(range(1, n + 1)))
