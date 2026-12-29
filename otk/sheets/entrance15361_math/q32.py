"""ข้อ 32 — กำธร is president with chance 1/10; the other two posts are not both boys.

``check`` lists the ordered choices."""
from fractions import Fraction as F
from itertools import permutations
from math import comb

PARAMS = {'boys': 6, 'girls': 4}
ANSWER = F(13, 180)
VARIANTS = [{'girls': 3}, {'boys': 5, 'girls': 5}]


def solve(boys=6, girls=4):
    n = boys + girls
    return F(1, n) * (1 - F(comb(boys - 1, 2), comb(n - 1, 2)))


def check(boys=6, girls=4):
    rows = list(permutations(range(boys + girls), 3))      # 0 is กำธร, the girls come last
    return F(sum(r[0] == 0 and max(r) >= boys for r in rows), len(rows))
