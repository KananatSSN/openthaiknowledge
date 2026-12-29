"""ข้อ 29 — the second person has 6 of 7 days left.

``check`` lists the pairs of days."""
from fractions import Fraction as F

PARAMS = {'days': 7}
ANSWER = F(6, 7)
VARIANTS = [{'days': 12}, {'days': 5}]


def solve(days=7):
    return F(days - 1, days)


def check(days=7):
    return F(sum(a != b for a in range(days) for b in range(days)), days ** 2)
