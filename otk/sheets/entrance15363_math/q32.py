"""ข้อ 32 — wherever กวี sits, 2 of the other 19 seats are beside him.

``check`` lists the pairs of seats."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'tables': 2, 'seats': 10}
ANSWER = F(2, 19)
VARIANTS = [{'tables': 3}, {'seats': 6}]


def solve(tables=2, seats=10):
    return F(2, tables * seats - 1)


def check(tables=2, seats=10):
    pairs = list(permutations([(t, s) for t in range(tables) for s in range(seats)], 2))
    return F(sum(a[0] == b[0] and (a[1] - b[1]) % seats in (1, seats - 1) for a, b in pairs), len(pairs))
