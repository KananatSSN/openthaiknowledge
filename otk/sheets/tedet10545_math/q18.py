"""ข้อ 18 — Two of the 4 points on each line.

``check`` draws every quadrilateral; n is the number of points on a line."""
from math import comb
from itertools import combinations

PARAMS = {'n': 4}
ANSWER = 36
VARIANTS = [{'n': 5}]


def solve(n=4):
    return comb(n, 2) ** 2


def check(n=4):
    return sum(len({x for x, y in p if y == 0}) == 2 for p in combinations([(x, y) for x in range(n) for y in (0, 1)], 4) if sum(y for _, y in p) == 2)

