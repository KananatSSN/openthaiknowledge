"""ข้อ 10 — split 8 as 3 + 5, 4 + 4 or 5 + 3: 20·6 + 15·15 + 6·20 = 465.

``check`` lists the choices of questions."""
from itertools import combinations
from math import comb

PARAMS = {'half': 6, 'need': 8, 'least': 3}
ANSWER = 465
VARIANTS = [{'need': 7}, {'half': 5, 'need': 6, 'least': 2}]


def solve(half=6, need=8, least=3):
    return sum(comb(half, k) * comb(half, need - k) for k in range(least, need - least + 1))


def check(half=6, need=8, least=3):
    return sum(least <= sum(q < half for q in c) <= need - least for c in combinations(range(2 * half), need))
