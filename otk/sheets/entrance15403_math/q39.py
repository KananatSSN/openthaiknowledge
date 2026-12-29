"""ข้อ 39 — Only the room for three can hold them: 1/C(7, 3) = 1/35.

``check`` lists the ways to fill the rooms."""
from fractions import Fraction as F
from itertools import permutations
from math import comb

PARAMS = {'women': 3}
ANSWER = F(1, 35)
VARIANTS = [{'women': 2}]


def solve(women=3):
    if women == 3:
        return F(1, comb(7, 3))
    return F(3 + 1 + 1, comb(7, 2))             # two of the places of one room


def check(women=3):
    rooms = (0, 0, 0, 1, 1, 2, 2)
    v = [len({rooms[s] for s in p}) == 1 for p in permutations(range(7), women)]
    return F(sum(v), len(v))
