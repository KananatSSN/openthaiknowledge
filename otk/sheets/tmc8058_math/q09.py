"""ข้อ 9 — Two balls below 5 and two above: C(4, 2) · C(5, 2)/C(10, 5) = 60/252 = 5/21.

``check`` lists the draws; m is the median."""
from itertools import combinations
from math import comb

PARAMS = {'m': 5}
ANSWER = 5 / 21
VARIANTS = [{'m': 3}]


def solve(m=5):
    return comb(m - 1, 2) * comb(10 - m, 2) / comb(10, 5)


def check(m=5):
    draws = list(combinations(range(1, 11), 5))
    return sum(d[2] == m for d in draws) / len(draws)
