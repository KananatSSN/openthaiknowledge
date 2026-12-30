"""ข้อ 23 — 3 beats 2; 5 and 7 beat 2 and 4: 5 of the 9 pairs.

``check`` lists all 36 throws; top is the 9 of the red die."""
from itertools import product

PARAMS = {'top': 9}
ANSWER = 5 / 9
VARIANTS = [{'top': 6}]


def solve(top=9):
    return sum(b > r for b in (3, 5, 7) for r in (2, 4, top)) / 9


def check(top=9):
    return sum(b > r for b, r in product((3, 3, 5, 5, 7, 7), (2, 2, 4, 4, top, top))) / 36
