"""ข้อ 35 — 5 left-handed men, 2 left-handed women, 3 others: 15 + 30 + 20 + 10 = 75 of 120.

``check`` lists the choices."""
from itertools import combinations
from math import comb

PARAMS = {'n': 3}
ANSWER = 15 / 24
VARIANTS = [{'n': 2}]


def solve(n=3):
    good = sum(comb(5, m) * comb(2, w) * comb(3, n - m - w) for m in range(n + 1) for w in range(m) if m + w <= n)
    return good / comb(10, n)


def check(n=3):
    c = list(combinations('MMMMMWWxxx', n))
    return sum(p.count('M') > p.count('W') for p in c) / len(c)
