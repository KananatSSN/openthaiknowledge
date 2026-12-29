"""ข้อ 33 — 4 · (C(7, 3) − C(5, 3)).

``check`` lists the groups."""
from itertools import combinations
from math import comb

PARAMS = {'girls': 2}
ANSWER = 100
VARIANTS = [{'girls': 3}, {'girls': 1}]


def solve(girls=2):
    return 4 * (comb(5 + girls, 3) - comb(5, 3))


def check(girls=2):
    people = 'TTTTBBBBB' + 'G' * girls
    return sum(c.count('T') == 1 and 'G' in c for c in combinations(people, 4))
