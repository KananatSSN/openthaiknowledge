"""ข้อ 15 — 15 pets, so 9 cats.

``check`` adds cats until the share is right; d is the number of dogs."""
from fractions import Fraction

PARAMS = {'d': 6}
ANSWER = 2
VARIANTS = [{'d': 8}]


def solve(d=6):
    return d * 5 // 2 - d - 7


def check(d=6):
    cats = 7
    while Fraction(d, d + cats) != Fraction(2, 5):
        cats += 1
    return cats - 7

