"""ข้อ 50 — both: 1/5; at least one: 5/15 + 8/15 − 3/15.

``check`` counts pupils out of 15."""
from fractions import Fraction as F

PARAMS = {'m': 5, 'c': 8, 'most': 12}           # in fifteenths
ANSWER = F(2, 3)
VARIANTS = [{'most': 13}, {'c': 9}]


def solve(m=5, c=8, most=12):
    return F(m + c - (15 - most), 15)


def check(m=5, c=8, most=12):
    for both in range(min(m, c) + 1):
        none = 15 - (m + c - both)
        if none >= 0 and none + (m - both) + (c - both) == most:
            return F(m + c - both, 15)
