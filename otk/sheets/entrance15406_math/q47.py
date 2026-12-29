"""ข้อ 47 — 4! = 24.

``check`` lists the seatings and counts turned ones once."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 5}
ANSWER = 24
VARIANTS = [{'n': 6}]


def solve(n=5):
    return factorial(n - 1)


def check(n=5):
    return len({p[p.index(0):] + p[:p.index(0)] for p in permutations(range(n))})
