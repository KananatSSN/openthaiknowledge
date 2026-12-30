"""ข้อ 26 — 6 · 5/2 = 15.

``check`` lists the pairs; n is the 6."""
from itertools import combinations

PARAMS = {'n': 6}
ANSWER = 15
VARIANTS = [{'n': 5}]


def solve(n=6):
    return n * (n - 1) // 2


def check(n=6):
    return len(list(combinations(range(n), 2)))

