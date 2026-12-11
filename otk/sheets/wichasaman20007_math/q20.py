"""ข้อ 20 — P(at least one A) = 1 − C(25, 3)/C(30, 3) = 1 − 2300/4060 = 88/203.

Group sizes and the number drawn. ``check`` lists every draw."""
import itertools
import math
from fractions import Fraction

PARAMS = {'groups': (5, 15, 10), 'k': 3}
ANSWER = Fraction(88, 203)
VARIANTS = [{'k': 2}, {'groups': (3, 4, 5)}, {'groups': (2, 8), 'k': 4}]


def solve(groups=(5, 15, 10), k=3):
    n = sum(groups)
    return 1 - Fraction(math.comb(n - groups[0], k), math.comb(n, k))


def check(groups=(5, 15, 10), k=3):
    pupils = [g for g, size in enumerate(groups) for _ in range(size)]
    draws = list(itertools.combinations(range(len(pupils)), k))
    return Fraction(sum(1 for d in draws if any(pupils[i] == 0 for i in d)), len(draws))
