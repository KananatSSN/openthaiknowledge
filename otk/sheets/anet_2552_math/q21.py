"""ข้อ 21 — 1 or 3 negative numbers: 2·C(5, 1)·C(5, 3) = 100 of 210, 10/21.

``neg``, ``pos`` and ``draw`` are the 5, 5 and 4. ``check`` lists the draws."""
from fractions import Fraction
from itertools import combinations
from math import comb, prod

PARAMS = {'neg': 5, 'pos': 5, 'draw': 4}
ANSWER = Fraction(10, 21)
VARIANTS = [{'neg': 3}, {'draw': 3}, {'neg': 2, 'pos': 6, 'draw': 2}]


def solve(neg, pos, draw):
    return Fraction(sum(comb(neg, k) * comb(pos, draw - k) for k in range(1, draw + 1, 2)), comb(neg + pos, draw))


def check(neg, pos, draw):
    slips = [-k for k in range(1, neg + 1)] + list(range(1, pos + 1))
    draws = list(combinations(slips, draw))
    return Fraction(sum(prod(d) < 0 for d in draws), len(draws))
