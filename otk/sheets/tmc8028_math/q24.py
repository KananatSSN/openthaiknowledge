"""ข้อ 24 — 10 · 9 ways to sit, less 2 · 9 with neighbours: 72.

``check`` lists the seats; n is the 10."""
from itertools import permutations

PARAMS = {'n': 10}
ANSWER = 72
VARIANTS = [{'n': 8}]


def solve(n=10):
    return n * (n - 1) - 2 * (n - 1)


def check(n=10):
    return sum(abs(a - b) > 1 for a, b in permutations(range(n), 2))

