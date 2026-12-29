"""ข้อ 36 — 6·6 committees of two and two, less 6 with no pair from one room: 30 of C(8, 4) = 70.

``check`` lists the committees."""
from itertools import combinations
from math import comb

PARAMS = {'n': 4}
ANSWER = 15 / 35
VARIANTS = [{'n': 5}]


def solve(n=4):
    return (comb(n, 2) ** 2 - comb(n, 2) * comb(n - 2, 2)) / comb(2 * n, 4)


def check(n=4):
    good = total = 0
    for c in combinations([(r, s) for r in range(n) for s in 'MF'], 4):
        men, women = {r for r, s in c if s == 'M'}, {r for r, s in c if s == 'F'}
        total += 1
        good += len(men) == len(women) == 2 and bool(men & women)
    return good / total
