"""ข้อ 25 — 4 · 3 of the C(7, 2) = 21 pairs: 12/21.

``check`` lists the pairs; y is the number of yellow ones."""
from itertools import combinations

PARAMS = {'y': 4}
ANSWER = 0.5714285714285714
TOL = 1e-09
VARIANTS = [{'y': 5}]


def solve(y=4):
    return y * 3 / ((y + 3) * (y + 2) / 2)


def check(y=4):
    pairs = list(combinations('Y' * y + 'OOO', 2))
    return sum(len(set(p)) == 2 for p in pairs) / len(pairs)

