"""ข้อ 15 — 4 of the first 6 and 3 of the last 9: C(6, 4)·C(9, 3) = 15 · 84 = 1,260.

``check`` lists the choices of 7 questions."""
from itertools import combinations
from math import comb

PARAMS = {'first': (6, 4), 'last': (9, 3)}
ANSWER = 1260
VARIANTS = [{'first': (6, 2)}, {'last': (8, 5)}, {'first': (5, 3), 'last': (7, 4)}]


def solve(first=(6, 4), last=(9, 3)):
    return comb(*first) * comb(*last)


def check(first=(6, 4), last=(9, 3)):
    n = first[0] + last[0]
    return sum(sum(q < first[0] for q in c) == first[1] for c in combinations(range(n), first[1] + last[1]))
