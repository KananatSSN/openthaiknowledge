"""ข้อ 20 — each i stays in place in 4! = 24 of the functions, so the sum is 24(2 + 4 + 8 + 16 + 32) = 1488.

``n`` is the 5. ``check`` lists the functions."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 5}
ANSWER = 1488
VARIANTS = [{'n': 3}, {'n': 4}, {'n': 7}]


def solve(n):
    return factorial(n - 1) * (2 ** (n + 1) - 2)


def check(n):
    return sum(2 ** i for f in permutations(range(1, n + 1)) for i, v in enumerate(f, 1) if i == v)
