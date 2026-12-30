"""ข้อ 3 — 9,000,000 ÷ 10,000.

``check`` counts tree by tree; n is the number of sheets."""
from fractions import Fraction

PARAMS = {'n': 9000000}
ANSWER = 900
VARIANTS = [{'n': 8000000}]


def solve(n=9000000):
    return Fraction(n, 10000)


def check(n=9000000):
    trees = 0
    while trees * 10000 < n:
        trees += 1
    return trees

