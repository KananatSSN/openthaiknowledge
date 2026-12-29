"""ข้อ 7 — แดง has 2 of the other 8 seats beside ดำ.

``check`` lists the pairs of seats."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'n': 9}
ANSWER = 0.75
VARIANTS = [{'n': 6}, {'n': 11}]


def solve(n=9):
    return 1 - F(2, n - 1)


def check(n=9):
    rows = list(permutations(range(n), 2))
    return F(sum((a - b) % n not in (1, n - 1) for a, b in rows), len(rows))
