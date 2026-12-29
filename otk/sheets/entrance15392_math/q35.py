"""ข้อ 35 — 5·4·3·2 of the 5⁴ functions.

``check`` lists the functions."""
from itertools import product
from math import perm

PARAMS = {'b': 5}
ANSWER = 120 / 625
VARIANTS = [{'b': 6}]


def solve(b=5):
    return perm(b, 4) / b ** 4


def check(b=5):
    f = list(product(range(b), repeat=4))
    return sum(len(set(x)) == 4 for x in f) / len(f)
