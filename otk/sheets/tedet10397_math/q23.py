"""ข้อ 23 — An apple is 192 g.

``check`` counts in plums; p is the weight of a plum."""
from fractions import Fraction

PARAMS = {'p': 48}
ANSWER = 720
VARIANTS = [{'p': 40}]


def solve(p=48):
    apple = Fraction(8 * p, 2)
    return 3 * apple + 3 * p


def check(p=48):
    plums = 3 * (8 // 2) + 3
    return sum(p for _ in range(plums))

