"""ข้อ 26 — 12 one-to-one functions, less 3 with f(1) = 1, less 3 with f(2) = 2, plus the one with both: 7.

``n`` is the size of B. ``check`` lists the functions."""
from itertools import permutations

PARAMS = {'n': 4}
ANSWER = 7
VARIANTS = [{'n': 2}, {'n': 3}, {'n': 7}]


def solve(n):
    return n * (n - 1) - 2 * (n - 1) + 1


def check(n):
    return sum(a != 1 and b != 2 for a, b in permutations(range(1, n + 1), 2))
