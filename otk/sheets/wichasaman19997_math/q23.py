"""ข้อ 23 — the product is odd only when all three are odd: C(5, 3)/C(9, 3) = 10/84, so P(even) = 37/42.

The answer is P(product of k cards from 1..n is even). ``check`` lists every hand."""

from fractions import Fraction
from itertools import combinations
from math import comb, prod

PARAMS = {'n': 9, 'k': 3}
ANSWER = Fraction(37, 42)
VARIANTS = [{'k': 2}, {'n': 10}, {'n': 7, 'k': 4}]


def solve(n=9, k=3):
    return 1 - Fraction(comb((n + 1) // 2, k), comb(n, k))


def check(n=9, k=3):
    hands = list(combinations(range(1, n + 1), k))
    return Fraction(sum(1 for h in hands if prod(h) % 2 == 0), len(hands))
