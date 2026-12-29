"""ข้อ 34 — the first boy has one of each kind in 2⁴ of the C(8, 4) hands, and then so has the second.

``check`` lists the hands."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'kinds': 4}
ANSWER = F(8, 35)
VARIANTS = [{'kinds': 3}, {'kinds': 5}]


def solve(kinds=4):
    return F(2 ** kinds, comb(2 * kinds, kinds))


def check(kinds=4):
    hands = list(combinations(range(2 * kinds), kinds))
    return F(sum(len({x // 2 for x in h}) == kinds for h in hands), len(hands))
