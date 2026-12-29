"""ข้อ 31 — each friend says yes or no: 1 − (1 + 6 + 15)/64 = 42/64 = 21/32.

The question gives no chance for "yes", so it is taken as 1/2 for each friend. ``check`` lists the 64 outcomes."""
from fractions import Fraction
from itertools import product
from math import comb

PARAMS = {'n': 6, 'least': 3}
ANSWER = Fraction(21, 32)
VARIANTS = [{'least': 4}, {'n': 5}]


def solve(n=6, least=3):
    return 1 - Fraction(sum(comb(n, k) for k in range(least)), 2 ** n)


def check(n=6, least=3):
    rows = list(product((0, 1), repeat=n))
    return Fraction(sum(sum(r) >= least for r in rows), len(rows))
