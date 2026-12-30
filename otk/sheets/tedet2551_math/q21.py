"""ข้อ 21 — Each of the other three comes or not.

``check`` lists all groups of friends; n is the 5 friends."""
from itertools import combinations

PARAMS = {'n': 5}
ANSWER = 8
VARIANTS = [{'n': 6}]


def solve(n=5):
    return 2 ** (n - 2)


def check(n=5):
    return sum({0, 1} <= set(g) for k in range(n + 1) for g in combinations(range(n), k))

