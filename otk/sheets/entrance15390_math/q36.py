"""ข้อ 36 — 6 of 10 marks: both threes, or one three and three of the four ones: 1 + 2 · 4.

``check`` lists the right-and-wrong patterns."""
from itertools import product
from math import comb

PARAMS = {'marks': 6}
ANSWER = 9
VARIANTS = [{'marks': 5}, {'marks': 7}]


def solve(marks=6):
    return sum(comb(2, k) * comb(4, marks - 3 * k) for k in range(3) if 0 <= marks - 3 * k)


def check(marks=6):
    return sum(3 * p[0] + 3 * p[1] + sum(p[2:]) == marks for p in product((0, 1), repeat=6))
