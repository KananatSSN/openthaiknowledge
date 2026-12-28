"""ข้อ 25 — Eight of the twelve cards are not A: 8/12 · 7/11 = 14/33.

``check`` lists the ordered draws."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'each': 4, 'kinds': 3}
ANSWER = Fraction(14, 33)
VARIANTS = [{'each': 3}, {'kinds': 4}, {'each': 5, 'kinds': 2}]


def solve(each=4, kinds=3):
    n, good = each * kinds, each * (kinds - 1)
    return Fraction(good, n) * Fraction(good - 1, n - 1)


def check(each=4, kinds=3):
    cards = [k for k in range(kinds) for _ in range(each)]
    draws = [a != 0 and b != 0 for a, b in permutations(cards, 2)]
    return Fraction(sum(draws), len(draws))
