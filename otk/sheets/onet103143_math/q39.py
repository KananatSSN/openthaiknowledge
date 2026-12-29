"""ข้อ 39 — 1,000 codes less 10 · 9 · 8 = 720 with three different digits leaves 280.

``check`` lists the codes."""
from itertools import product
from math import perm

PARAMS = {'digits': 10, 'length': 3}
ANSWER = 280
VARIANTS = [{'digits': 6}, {'length': 4}]


def solve(digits=10, length=3):
    return digits ** length - perm(digits, length)


def check(digits=10, length=3):
    return sum(len(set(c)) < length for c in product(range(digits), repeat=length))
