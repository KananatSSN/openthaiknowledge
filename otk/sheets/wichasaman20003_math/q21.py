"""ข้อ 21 — the product is non-negative if 0 is chosen (C(8, 3) = 56) or, without 0, an even number of the four negatives is chosen
(1 + 36 + 1 = 38): 94/126 = 47/63.

The answer is P(product ≥ 0). ``check`` lists every choice and multiplies."""

from fractions import Fraction
from itertools import combinations
from math import comb, prod

PARAMS = {'digits': (-7, -5, -3, -1, 0, 2, 4, 6, 10), 'k': 4}
ANSWER = Fraction(47, 63)
VARIANTS = [{'k': 3}, {'digits': (-3, -2, -1, 1, 2, 3), 'k': 2}, {'digits': (-4, -2, 0, 0, 1, 5, 8), 'k': 3}]


def solve(digits=PARAMS['digits'], k=4):
    neg = sum(1 for d in digits if d < 0)
    zero = sum(1 for d in digits if d == 0)
    pos = len(digits) - neg - zero
    nonzero = sum(comb(neg, j) * comb(pos, k - j) for j in range(0, k + 1, 2))
    return Fraction(comb(len(digits), k) - comb(neg + pos, k) + nonzero, comb(len(digits), k))


def check(digits=PARAMS['digits'], k=4):
    picks = list(combinations(range(len(digits)), k))
    return Fraction(sum(1 for p in picks if prod(digits[i] for i in p) >= 0), len(picks))
