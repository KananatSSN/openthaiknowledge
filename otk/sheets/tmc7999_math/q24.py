"""ข้อ 24 — 6 beats 3 and 5; 8 beats 3, 5 and 7: 5 of the 9 pairs.

``check`` lists all 36 throws; top is the 8 of the white die."""
from itertools import product

PARAMS = {'top': 8}
ANSWER = 5 / 9
VARIANTS = [{'top': 6}]


def solve(top=8):
    return sum(w > b for w in (1, 6, top) for b in (3, 5, 7)) / 9


def check(top=8):
    return sum(w > b for w, b in product((1, 1, 6, 6, top, top), (3, 3, 5, 5, 7, 7))) / 36

