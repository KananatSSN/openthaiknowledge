"""ข้อ 19 — Choose the team that beats the other three; the remaining 3 matches are free: 4·2³ = 32.

``check`` lists every set of results."""
from itertools import combinations, product
from math import comb

PARAMS = {'teams': 4}
ANSWER = 32
VARIANTS = [{'teams': 3}, {'teams': 5}, {'teams': 6}]


def solve(teams=4):
    return teams * 2 ** comb(teams - 1, 2)


def check(teams=4):
    pairs = list(combinations(range(teams), 2))
    return sum(any(w.count(t) == teams - 1 for t in range(teams))
               for w in product(*pairs))
