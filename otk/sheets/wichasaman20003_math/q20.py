"""ข้อ 20 — the heights sum to 1440, mean 160; five children are shorter, so C(5, 3)/C(9, 3) = 10/84 = 5/42.

The answer is P(all k chosen are below the mean). ``check`` lists every choice."""

from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'h': (152, 153, 155, 158, 159, 160, 162, 166, 175), 'k': 3}
ANSWER = Fraction(5, 42)
VARIANTS = [{'k': 2}, {'h': (150, 151, 152, 160, 161, 170), 'k': 2}, {'h': (1, 2, 3, 4, 100), 'k': 4}]


def solve(h=PARAMS['h'], k=3):
    m = Fraction(sum(h), len(h))
    low = sum(1 for x in h if x < m)
    return Fraction(comb(low, k), comb(len(h), k))


def check(h=PARAMS['h'], k=3):
    m = sum(h) / len(h)
    picks = list(combinations(h, k))
    return Fraction(sum(1 for p in picks if all(x < m for x in p)), len(picks))
