"""ข้อ 1 — f(1), f(2), f(3), f(4) have 2, 3, 4 and 4 choices.

``check`` lists all the functions."""
from itertools import product
from math import prod

PARAMS = {'n': 4, 'k': 1}
ANSWER = 96
VARIANTS = [{'n': 5}, {'k': 0}]


def solve(n=4, k=1):
    return prod(min(x + k, n) for x in range(1, n + 1))


def check(n=4, k=1):
    return sum(all(y <= x + k for x, y in enumerate(f, 1)) for f in product(range(1, n + 1), repeat=n))
