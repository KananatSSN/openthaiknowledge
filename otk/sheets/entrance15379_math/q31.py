"""ข้อ 31 — 6/36 for a 7 and 3/36 for a 10.

``check`` lists the four dice."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'first': 7, 'second': 10}
ANSWER = F(1, 72)
VARIANTS = [{'second': 9}, {'first': 5}]


def solve(first=7, second=10):
    return F(6 - abs(first - 7), 36) * F(6 - abs(second - 7), 36)


def check(first=7, second=10):
    return F(sum(a + b == first and c + d == second for a, b, c, d in product(range(1, 7), repeat=4)), 6 ** 4)
