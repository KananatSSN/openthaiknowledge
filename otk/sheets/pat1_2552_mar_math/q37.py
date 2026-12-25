"""ข้อ 37 — one bag of each kind: 4·3·2·1 = 24 of C(10, 4) = 210 ways, 4/35.

``bags`` are the numbers of bags. ``check`` lists the draws."""
from fractions import Fraction
from itertools import combinations
from math import comb, prod

PARAMS = {'bags': (4, 3, 2, 1)}
ANSWER = Fraction(4, 35)
VARIANTS = [{'bags': (1, 1, 1, 1)}, {'bags': (3, 3, 3)}, {'bags': (5, 2, 2, 2)}]


def solve(bags):
    return Fraction(prod(bags), comb(sum(bags), len(bags)))


def check(bags):
    pile = [k for k, n in enumerate(bags) for _ in range(n)]
    draws = list(combinations(pile, len(bags)))
    return Fraction(sum(len(set(d)) == len(bags) for d in draws), len(draws))
