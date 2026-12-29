"""ข้อ 35 — 2⁷ − 1 − 7 − 21 = 99 sets of three or more points.

``check`` lists them."""
from itertools import combinations

PARAMS = {'n': 7}
ANSWER = 99
VARIANTS = [{'n': 6}]


def solve(n=7):
    return 2 ** n - 1 - n - n * (n - 1) // 2


def check(n=7):
    return sum(1 for k in range(3, n + 1) for _ in combinations(range(n), k))
