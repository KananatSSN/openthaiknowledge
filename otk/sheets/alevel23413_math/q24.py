"""ข้อ 24 — Sums 9, 10, 11 and 12 come in 4 + 3 + 2 + 1 = 10 of 36 ways: 5/18.

``check`` lists the rolls."""
from fractions import Fraction
from itertools import product

PARAMS = {'least': 9}
ANSWER = Fraction(5, 18)
VARIANTS = [{'least': 10}, {'least': 8}, {'least': 11}]


def solve(least=9):
    k = 13 - least                               # 1 + 2 + … + k, for sums above 7
    return Fraction(k * (k + 1) // 2, 36)


def check(least=9):
    return Fraction(sum(a + b >= least for a, b in product(range(1, 7), repeat=2)), 36)
