"""ข้อ 26 — 4³ − 4 · 3 · 2.

``check`` lists the functions."""
from itertools import product
from math import perm

PARAMS = {'a': 3, 'b': 4}
ANSWER = 40
VARIANTS = [{'b': 3}, {'a': 2}]


def solve(a=3, b=4):
    return b ** a - perm(b, a)


def check(a=3, b=4):
    return sum(len(set(f)) < a for f in product(range(b), repeat=a))
