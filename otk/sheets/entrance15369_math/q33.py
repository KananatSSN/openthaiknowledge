"""ข้อ 33 — 1 − (5 · 3 · 2)/C(10, 3).

``check`` lists the hands."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'c': (5, 3, 2)}
ANSWER = 0.75
VARIANTS = [{'c': (4, 3, 3)}, {'c': (6, 3, 1)}]


def solve(c=(5, 3, 2)):
    return 1 - F(c[0] * c[1] * c[2], comb(sum(c), 3))


def check(c=(5, 3, 2)):
    hands = list(combinations('w' * c[0] + 'g' * c[1] + 'b' * c[2], 3))
    return F(sum(len(set(h)) < 3 for h in hands), len(hands))
