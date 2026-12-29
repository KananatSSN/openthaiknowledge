"""ข้อ 13 — Favourable: 5·C(5, 2) + 10·5 + 10·2 + 10 = 130 of 220, i.e. 13/22.

``check`` lists the teams; w is the number of women swimmers."""
from itertools import combinations
from math import comb

PARAMS = {'w': 2}
ANSWER = 13 / 22
VARIANTS = [{'w': 1}]


def solve(w=2):
    ways = sum(comb(5, m) * comb(w, k) * comb(5, 3 - m - k) for m in range(4) for k in range(m) if m + k <= 3)
    return ways / comb(10 + w, 3)


def check(w=2):
    people = 'M' * 5 + 'W' * w + '-' * 5
    teams = list(combinations(people, 3))
    return sum(t.count('M') > t.count('W') for t in teams) / len(teams)
