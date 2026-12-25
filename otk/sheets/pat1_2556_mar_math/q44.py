"""ข้อ 44 — 15·15 = 225 ways in all; with no pair from one district the women come from the other 4 districts: 15·6 = 90. 225 − 90 = 135.

There are n districts. ``check`` lists the committees."""
from itertools import combinations
from math import comb

PARAMS = {'n': 6}
ANSWER = 135
VARIANTS = [{'n': 4}, {'n': 5}, {'n': 8}]


def solve(n):
    return comb(n, 2) ** 2 - comb(n, 2) * comb(n - 2, 2)


def check(n):
    pairs = list(combinations(range(n), 2))
    return sum(bool(set(m) & set(w)) for m in pairs for w in pairs)
