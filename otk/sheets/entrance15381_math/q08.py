"""ข้อ 8 — C(6, 4) · C(4, 3)/C(10, 7) = 60/120.

``check`` lists the teams."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'masons': 6, 'joiners': 4, 'm': 4, 'j': 3}
ANSWER = 0.5
VARIANTS = [{'m': 5, 'j': 2}, {'joiners': 5}]


def solve(masons=6, joiners=4, m=4, j=3):
    return F(comb(masons, m) * comb(joiners, j), comb(masons + joiners, m + j))


def check(masons=6, joiners=4, m=4, j=3):
    teams = list(combinations('m' * masons + 'j' * joiners, m + j))
    return F(sum(t.count('m') == m for t in teams), len(teams))
