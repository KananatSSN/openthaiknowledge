"""ข้อ 6 — The 10th and 11th values are 69 and 71.

``check`` sorts the values; f is the last leaf of the stem 6."""
from fractions import Fraction
from statistics import median

PARAMS = {'f': 9}
ANSWER = 70
VARIANTS = [{'f': 7}]


def solve(f=9):
    return Fraction(60 + f + 71, 2)


def check(f=9):
    rows = {5: (1, 2, 5, 8), 6: (3, 5, 5, 6, 7, f), 7: (1, 2, 4, 8, 8), 8: (2, 3, 7, 9), 9: (4,)}
    return median(10 * s + x for s, r in rows.items() for x in r)

