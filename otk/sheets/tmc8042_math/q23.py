"""ข้อ 23 — 10 of the 30 choose animation only, so C(10, 3)/C(30, 3) = 120/4060 = 6/203.

``check`` builds the group and lists the draws; e is the number who like financial engineering."""
from itertools import combinations
from math import comb

PARAMS = {'e': 20}
ANSWER = 6 / 203
VARIANTS = [{'e': 18}]


def solve(e=20):
    return comb(30 - e, 3) / comb(30, 3)


def check(e=20):
    group = [(k < e, k >= 5) for k in range(30)]              # 25 like animation, everyone likes something
    draws = list(combinations(group, 3))
    return sum(all(a and not f for f, a in d) for d in draws) / len(draws)
