"""ข้อ 48 — (C(3,2) + C(3,3))/2³ = 4/8 = 1/2.

At least k right out of n true/false guesses. ``check`` lists all answer sheets."""
import math
from fractions import Fraction
from itertools import product

PARAMS = {'n': 3, 'k': 2}
ANSWER = Fraction(1, 2)
VARIANTS = [{'n': 4}, {'n': 5, 'k': 3}, {'n': 5, 'k': 4}]


def solve(n=3, k=2):
    return Fraction(sum(math.comb(n, j) for j in range(k, n + 1)), 2 ** n)


def check(n=3, k=2):
    sheets = list(product((0, 1), repeat=n))
    return Fraction(sum(sum(s) >= k for s in sheets), len(sheets))
