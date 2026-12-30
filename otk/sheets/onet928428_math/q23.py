"""ข้อ 23 — 3 · 2 of the C(5, 2) = 10 pairs: 6/10.

``check`` lists the pairs; b is the number of boys."""
from itertools import combinations

PARAMS = {'b': 3}
ANSWER = 0.6
TOL = 1e-09
VARIANTS = [{'b': 4}]


def solve(b=3):
    return b * 2 / ((b + 2) * (b + 1) / 2)


def check(b=3):
    pairs = list(combinations('B' * b + 'GG', 2))
    return sum(set(p) == {'B', 'G'} for p in pairs) / len(pairs)

