"""ข้อ 23 — 8 is second largest when one pick is 9 or 10 and three come from 1–7: 2 · C(7, 3) = 70 of
C(10, 5) = 252 draws, so 5/18.

The answer is the probability that v is the rank-th largest of k drawn from 1–n. ``check`` lists every draw."""

from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 10, 'k': 5, 'v': 8, 'rank': 2}
ANSWER = Fraction(5, 18)
VARIANTS = [{'v': 7}, {'rank': 3}, {'n': 12, 'k': 4, 'v': 9, 'rank': 1}]


def solve(n=10, k=5, v=8, rank=2):
    return Fraction(comb(n - v, rank - 1) * comb(v - 1, k - rank), comb(n, k))


def check(n=10, k=5, v=8, rank=2):
    draws = list(combinations(range(1, n + 1), k))
    return Fraction(sum(1 for d in draws if sorted(d, reverse=True)[rank - 1] == v), len(draws))
