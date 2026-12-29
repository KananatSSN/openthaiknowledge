"""ข้อ 49 — 3 of the first 5 and 7 of the other 8: 10·8 = 80.

``check`` lists the choices of ten."""
from itertools import combinations
from math import comb

PARAMS = {'must': 3}
ANSWER = 80
VARIANTS = [{'must': 4}]


def solve(must=3):
    return comb(5, must) * comb(8, 10 - must)


def check(must=3):
    return sum(sum(q < 5 for q in c) == must for c in combinations(range(13), 10))
