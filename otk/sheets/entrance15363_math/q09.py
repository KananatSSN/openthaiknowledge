"""ข้อ 9 — f(1) = 1 in 9 ways, f(2) = 2 in 9 ways, both in 1 way.

``check`` lists the one-to-one functions."""
from itertools import permutations

PARAMS = {'n': 10}
ANSWER = 17
VARIANTS = [{'n': 8}, {'n': 5}]


def solve(n=10):
    return 2 * (n - 1) - 1


def check(n=10):
    return sum(f[0] == 1 or f[1] == 2 for f in permutations(range(1, n + 1), 2))
