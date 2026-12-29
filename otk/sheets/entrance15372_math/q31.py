"""ข้อ 31 — all 3⁶ less the 3³ with all three fixed.

``check`` lists the functions."""
from itertools import product

PARAMS = {'a': 6, 'b': 3}
ANSWER = 702
VARIANTS = [{'a': 5}, {'a': 4, 'b': 4}]


def solve(a=6, b=3):
    return b ** a - b ** (a - 3)


def check(a=6, b=3):
    return sum(f[0] != 1 or f[1] != 2 or f[2] != 3 for f in product(range(1, b + 1), repeat=a))
