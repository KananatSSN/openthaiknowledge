"""ข้อ 20 — b < c gives C(10, 4) = 210 quadruples and b = c gives C(10, 3) = 120: 330.

The answer is the count over digits 0 to D − 1. ``check`` tries every quadruple."""

PARAMS = {'D': 10}
ANSWER = 330
VARIANTS = [{'D': 5}, {'D': 7}, {'D': 12}]


def solve(D=10):
    from math import comb
    return comb(D, 4) + comb(D, 3)


def check(D=10):
    from itertools import product
    return sum(1 for a, b, c, d in product(range(D), repeat=4) if a < b <= c < d)
