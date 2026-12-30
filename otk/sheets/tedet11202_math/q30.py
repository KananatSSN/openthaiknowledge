"""ข้อ 30 — Permutations of 5 without a fixed point.

``check`` uses the rule D(n) = (n − 1)(D(n − 1) + D(n − 2)); n is the number of friends."""
from itertools import permutations

PARAMS = {'n': 5}
ANSWER = 44
VARIANTS = [{'n': 4}]


def solve(n=5):
    return sum(all(a != k for k, a in enumerate(p)) for p in permutations(range(n)))


def check(n=5):
    a, b = 1, 0
    for k in range(2, n + 1):
        a, b = b, (k - 1) * (a + b)
    return b
