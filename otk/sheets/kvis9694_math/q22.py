"""ข้อ 4.3 — five 4-choice questions guessed: P(at least 4 right) = (C(5, 4)·3 + 1)/4⁵ = 16/1024 = 1/64.

The answer is the probability. ``check`` lists all 4⁵ answer patterns.
"""

from fractions import Fraction
from itertools import product
from math import comb

PARAMS = {"Q": 5, "c": 4, "least": 4}
ANSWER = 1 / 64
VARIANTS = [{"least": 3}, {"c": 2}, {"Q": 6, "least": 5}]
TOL = 1e-12


def solve(Q=5, c=4, least=4):
    return float(sum(comb(Q, r) * (c - 1) ** (Q - r) for r in range(least, Q + 1)) * Fraction(1, c ** Q))


def check(Q=5, c=4, least=4):
    t = list(product(range(c), repeat=Q))
    return sum(1 for x in t if x.count(0) >= least) / len(t)
