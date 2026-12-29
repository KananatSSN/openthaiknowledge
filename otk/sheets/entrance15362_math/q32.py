"""ข้อ 32 — the girls take 4 of the 7 gaps between boys, or move as one block: 1/6 + 1/30.

``check`` lists the places the girls can stand in."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, perm

PARAMS = {'boys': 6, 'girls': 4}
ANSWER = 0.2
VARIANTS = [{'girls': 3}, {'boys': 4, 'girls': 3}]


def solve(boys=6, girls=4):
    apart = factorial(boys) * perm(boys + 1, girls)
    block = factorial(boys + 1) * factorial(girls)
    return F(apart + block, factorial(boys + girls))


def check(boys=6, girls=4):
    seats = list(combinations(range(boys + girls), girls))
    apart = sum(all(q - p > 1 for p, q in zip(s, s[1:])) for s in seats)
    return F(apart + sum(s[-1] - s[0] == girls - 1 for s in seats), len(seats))
