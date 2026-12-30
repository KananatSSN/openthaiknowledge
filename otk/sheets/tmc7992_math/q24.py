"""ข้อ 24 — (56 · 15 + 70 · 6 + 56)/2002 = 1316/2002 = 658/1001.

``check`` lists the draws; k is the least number of white balls."""
from itertools import combinations
from math import comb

PARAMS = {'k': 3}
ANSWER = 658 / 1001
VARIANTS = [{'k': 4}]


def solve(k=3):
    return sum(comb(8, w) * comb(6, 5 - w) for w in range(k, 6)) / comb(14, 5)


def check(k=3):
    draws = list(combinations(range(14), 5))
    return sum(sum(b < 8 for b in d) >= k for d in draws) / len(draws)
