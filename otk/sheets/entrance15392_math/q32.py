"""ข้อ 32 — 3 lifts for the two together, then 2 for the third man.

``check`` lists all the ways to choose lifts."""
from itertools import product

PARAMS = {'n': 3}
ANSWER = 6
VARIANTS = [{'n': 4}]


def solve(n=3):
    return n * (n - 1)


def check(n=3):
    return sum(a == b != c for a, b, c in product(range(n), repeat=3))
