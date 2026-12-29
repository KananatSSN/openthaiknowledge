"""ข้อ 2 — 3 members go to different ones of 5.

``check`` lists the functions."""
from itertools import product
from math import perm

PARAMS = {'a': 8, 'b': 6, 'both': 3}
ANSWER = 60
VARIANTS = [{'a': 7}, {'b': 5}]


def solve(a=8, b=6, both=3):
    return perm(a - both, b - both)


def check(a=8, b=6, both=3):
    A, B = set(range(a)), set(range(a - both, a - both + b))
    return sum(len(set(f)) == len(f) for f in product(A - B, repeat=len(B - A)))
