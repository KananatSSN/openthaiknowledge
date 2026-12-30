"""ข้อ 18 — Only three tails fail: 1 − 1/8 = 7/8.

``check`` lists the throws; k is the 2."""
from itertools import product
from math import comb

PARAMS = {'k': 2}
ANSWER = 0.875
VARIANTS = [{'k': 1}]


def solve(k=2):
    return sum(comb(3, i) for i in range(k + 1)) / 8


def check(k=2):
    return sum(w.count('T') <= k for w in product('HT', repeat=3)) / 8

