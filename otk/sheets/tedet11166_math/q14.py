"""ข้อ 14 — 26 baht each.

``check`` sells set by set; p is the profit."""
from fractions import Fraction

PARAMS = {'p': 3510}
ANSWER = 135
VARIANTS = [{'p': 3640}]


def solve(p=3510):
    return p / Fraction(130, 5)


def check(p=3510):
    sets = 0
    cost = 130 - 26
    while sets * 130 - sets * cost < p:
        sets += 1
    return sets

