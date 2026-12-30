"""ข้อ 4 — 1,500 ml for 5 children.

``check`` shares out one bottle after another; b is the number of bottles."""
from fractions import Fraction

PARAMS = {'b': 3}
ANSWER = 300
VARIANTS = [{'b': 4}]


def solve(b=3):
    return Fraction(b, 2) / 5 * 1000


def check(b=3):
    return sum(500 // 5 for _ in range(b))

