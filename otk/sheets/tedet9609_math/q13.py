"""ข้อ 13 — 12 kg for 1 kg of paper.

``check`` tries the weight; p is the weight of the paper."""
from fractions import Fraction

PARAMS = {'p': 2}
ANSWER = 24
VARIANTS = [{'p': 3}]


def solve(p=2):
    return 90 / Fraction(15, 2) * p


def check(p=2):
    return next(x for x in range(1, 999) if x * 15 == 90 * 2 * p)

