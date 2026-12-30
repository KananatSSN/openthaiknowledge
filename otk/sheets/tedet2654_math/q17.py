"""ข้อ 17 — 4 + 12 + 24 + 24.

``check`` lists the signals; n is the 4 lamps."""
from itertools import permutations

PARAMS = {'n': 4}
ANSWER = 64
VARIANTS = [{'n': 3}]


def solve(n=4):
    total, ways = 0, 1
    for k in range(n, 0, -1):
        ways *= k
        total += ways
    return total


def check(n=4):
    return sum(len(set(permutations(range(n), k))) for k in range(1, n + 1))

