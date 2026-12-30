"""ข้อ 8 — 18 claws a cat.

``check`` cuts cat by cat; c is the number of claws."""
from fractions import Fraction

PARAMS = {'c': 72}
ANSWER = 4
VARIANTS = [{'c': 90}]


def solve(c=72):
    return Fraction(c, 2 * 5 + 2 * 4)


def check(c=72):
    left, cats = c, 0
    while left > 0:
        left, cats = left - 5 - 5 - 4 - 4, cats + 1
    return cats if left == 0 else None

