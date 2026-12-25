"""ข้อ 38 — by the number of 3s: none 2⁵ − 2 = 30, one 5·(2⁴ − 2) = 70, two 10·(2³ − 2) = 60, in all 160.

The number has n digits and at most ``most`` 3s. ``check`` lists every number."""
from itertools import product
from math import comb

PARAMS = {'n': 5, 'most': 2}
ANSWER = 160
VARIANTS = [{'most': 1}, {'n': 6}, {'n': 7, 'most': 3}]


def solve(n, most):
    return sum(comb(n, j) * (2 ** (n - j) - 2) for j in range(most + 1))


def check(n, most):
    return sum(1 in row and 2 in row and row.count(3) <= most for row in product((1, 2, 3), repeat=n))
