"""ข้อ 36 — all four must be odd, and there are just 3 positive and 1 negative odd numbers: 1/C(8, 4).

``check`` multiplies out every draw."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod

PARAMS = {'draw': 4}
ANSWER = F(1, 70)
VARIANTS = [{'draw': 3}, {'draw': 2}]


def solve(draw=4):
    return F(comb(3, draw - 1), comb(8, draw))


def check(draw=4):
    c = [prod(x) for x in combinations((2, 4, 6, 1, 3, 5, -2, -1), draw)]
    return F(sum(p < 0 and p % 2 == 1 for p in c), len(c))
