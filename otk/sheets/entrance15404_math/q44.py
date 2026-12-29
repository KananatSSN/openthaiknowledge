"""ข้อ 44 — 7 candidates: C(7, 2) = 21 pairs, less the 2 pairs of one party.

``check`` lists the pairs."""
from itertools import combinations
from math import comb

PARAMS = {'teams': (2, 2, 1, 1, 1)}
ANSWER = 19
VARIANTS = [{'teams': (2, 2, 2, 1, 1)}]


def solve(teams=(2, 2, 1, 1, 1)):
    return comb(sum(teams), 2) - teams.count(2)


def check(teams=(2, 2, 1, 1, 1)):
    party = [i for i, n in enumerate(teams) for _ in range(n)]
    return sum(a != b for a, b in combinations(party, 2))
