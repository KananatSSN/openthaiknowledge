"""ข้อ 43 — f(1) = 1 in 9 ways, f(2) = 2 in 9 ways, both once: 17.

``check`` lists the one-to-one functions."""
from itertools import permutations

PARAMS = {'n': 10}
ANSWER = 17
VARIANTS = [{'n': 6}]


def solve(n=10):
    return 2 * (n - 1) - 1


def check(n=10):
    return sum(a == 1 or b == 2 for a, b in permutations(range(1, n + 1), 2))
