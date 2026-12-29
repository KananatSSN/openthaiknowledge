"""ข้อ 24 — (C(3, 2) + C(2, 2))/C(6, 2) = 4/15.

``check`` lists who sleeps where."""
from fractions import Fraction as F
from itertools import permutations
from math import comb

PARAMS = {'rooms': (3, 2, 1)}
ANSWER = F(4, 15)
VARIANTS = [{'rooms': (2, 2, 2)}, {'rooms': (4, 1, 1)}]


def solve(rooms=(3, 2, 1)):
    return F(sum(comb(r, 2) for r in rooms), comb(sum(rooms), 2))


def check(rooms=(3, 2, 1)):
    beds = [i for i, r in enumerate(rooms) for _ in range(r)]
    ways = list(permutations(beds))
    return F(sum(w[0] == w[1] for w in ways), len(ways))
