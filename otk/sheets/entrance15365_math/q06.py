"""ข้อ 6 — of the 5 other tickets, 2 share the colour and 1 the number.

``check`` lists the ordered draws."""
from fractions import Fraction as F
from itertools import permutations, product

PARAMS = {'n': 3}
ANSWER = 0.6
VARIANTS = [{'n': 4}, {'n': 5}]


def solve(n=3):
    return F(n, 2 * n - 1)


def check(n=3):
    draws = list(permutations(product('RG', range(n)), 2))
    return F(sum(a[0] == b[0] or a[1] == b[1] for a, b in draws), len(draws))
