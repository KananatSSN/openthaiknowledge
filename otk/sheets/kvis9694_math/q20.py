"""ข้อ 4.1.2 — P(exactly one of two right) = 6/4² = 3/8.

The answer is the probability. ``check`` lists all answer pairs.
"""

from fractions import Fraction
from itertools import product
from math import comb

PARAMS = {"Q": 2, "c": 4}
ANSWER = 0.375
VARIANTS = [{"Q": 3}, {"c": 5}, {"Q": 4, "c": 2}]
TOL = 1e-12


def solve(Q=2, c=4):
    return float(comb(Q, 1) * Fraction(1, c) * Fraction(c - 1, c) ** (Q - 1))


def check(Q=2, c=4):
    t = list(product(range(c), repeat=Q))
    return sum(1 for x in t if x.count(0) == 1) / len(t)
