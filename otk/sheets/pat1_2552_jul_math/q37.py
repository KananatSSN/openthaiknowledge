"""ข้อ 37 — 5·4·2 + 5·4·2 + 5·2·2 + 4·2·2 = 116 of C(13, 3) = 286 draws: 58/143.

``sweets`` are the numbers of each taste. ``check`` lists the draws."""
from fractions import Fraction
from itertools import combinations
from math import comb, prod

PARAMS = {'sweets': (5, 4, 2, 2)}
ANSWER = Fraction(58, 143)
VARIANTS = [{'sweets': (1, 1, 1, 1)}, {'sweets': (3, 3, 3)}, {'sweets': (6, 2, 1, 4)}]


def solve(sweets):
    return Fraction(sum(prod(c) for c in combinations(sweets, 3)), comb(sum(sweets), 3))


def check(sweets):
    bag = [k for k, n in enumerate(sweets) for _ in range(n)]
    draws = list(combinations(bag, 3))
    return Fraction(sum(len(set(d)) == 3 for d in draws), len(draws))
