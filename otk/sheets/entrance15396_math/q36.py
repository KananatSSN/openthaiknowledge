"""ข้อ 36 — C(6, 4) = 15 groups, each seated in 3! = 6 ways: 90.

``check`` lists seatings and joins those that differ by a turn."""
from itertools import permutations
from math import comb

PARAMS = {'n': 6}
ANSWER = 90
VARIANTS = [{'n': 5}]


def solve(n=6):
    return comb(n, 4) * 6


def check(n=6):
    return len({min(p[k:] + p[:k] for k in range(4)) for p in permutations(range(n), 4)})
