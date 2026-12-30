"""ข้อ 22 — 2 and 4 beat only 1, and 9 beats 1, 6 and 8: 5 of the 9 pairs.

``check`` lists all 36 throws; top is the 9 of the red die."""
from itertools import product

PARAMS = {'top': 9}
ANSWER = 5 / 9
VARIANTS = [{'top': 7}]


def solve(top=9):
    return sum(r > w for r in (2, 4, top) for w in (1, 6, 8)) / 9


def check(top=9):
    return sum(r > w for r, w in product((2, 2, 4, 4, top, top), (1, 1, 6, 6, 8, 8))) / 36

