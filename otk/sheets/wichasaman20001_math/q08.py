"""ข้อ 8 — C(8, 4)/C(9, 4) = 70/126 = 5/9.

The answer is P(a random k-subset of {1, …, n} avoids n). ``check`` lists every subset."""

from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 9, 'k': 4}
ANSWER = Fraction(5, 9)
VARIANTS = [{'k': 2}, {'n': 12, 'k': 5}, {'n': 6, 'k': 6}]


def solve(n=9, k=4):
    return Fraction(comb(n - 1, k), comb(n, k))


def check(n=9, k=4):
    subs = list(combinations(range(1, n + 1), k))
    return Fraction(sum(1 for s in subs if n not in s), len(subs))
