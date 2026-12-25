"""ข้อ 46 — 720 ways in all; ก and ข side by side in one row: 4 pairs of places, 2 orders and 4! for the others, 192. 720 − 192 = 528.

Two rows of ``w`` places for 2w people. ``check`` lists the places of ก and ข."""
from math import factorial

PARAMS = {'w': 3}
ANSWER = 528
VARIANTS = [{'w': 2}, {'w': 4}, {'w': 5}]


def solve(w):
    return factorial(2 * w) - 2 * (w - 1) * 2 * factorial(2 * w - 2)


def check(w):
    places = [(r, c) for r in (0, 1) for c in range(w)]
    good = sum(p != q and not (p[0] == q[0] and abs(p[1] - q[1]) == 1) for p in places for q in places)
    for k in range(1, 2 * w - 1):                         # the others fill the places left
        good *= k
    return good
