"""ข้อ 2 — 4 · 3 · 2.

``check`` lists all the functions."""
from itertools import product
from math import perm

PARAMS = {'a': 3, 'b': 4}
ANSWER = 24
VARIANTS = [{'b': 5}, {'a': 2}]


def solve(a=3, b=4):
    return perm(b, a)


def check(a=3, b=4):
    return sum(len(set(f)) == a for f in product(range(b), repeat=a))
