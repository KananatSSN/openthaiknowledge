"""ข้อ 19 — 6 left-handed boys, 2 left-handed girls and 4 others: 369 of 495 choices, i.e. 41/55.

``check`` lists the choices; b is the number of left-handed boys among 8 left-handed students."""
from itertools import combinations
from math import comb

PARAMS = {'b': 6}
ANSWER = 41 / 55
VARIANTS = [{'b': 5}]


def solve(b=6):
    g = 8 - b
    return sum(comb(b, m) * comb(g, w) * comb(4, 4 - m - w) for m in range(5) for w in range(m) if m + w <= 4) / 495


def check(b=6):
    group = 'B' * b + 'G' * (8 - b) + '-' * 4
    picks = list(combinations(group, 4))
    return sum(p.count('B') > p.count('G') for p in picks) / len(picks)
