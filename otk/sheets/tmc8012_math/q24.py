"""ข้อ 24 — Tails has the probability 1/3: (10 · 4 + 5 · 2 + 1)/243 = 51/243 = 17/81.

``check`` lists the 32 results; k is the ratio of heads to tails."""
from itertools import product
from math import comb

PARAMS = {'k': 2}
ANSWER = 17 / 81
VARIANTS = [{'k': 3}]


def solve(k=2):
    return sum(comb(5, t) * k ** (5 - t) for t in (3, 4, 5)) / (k + 1) ** 5


def check(k=2):
    total = 0
    for r in product((0, 1), repeat=5):                 # 1 = tails
        p = 1
        for t in r:
            p *= 1 / (k + 1) if t else k / (k + 1)
        total += p if sum(r) >= 3 else 0
    return total
