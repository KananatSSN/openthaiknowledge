"""ข้อ 31 — C(6, 2) · C(5, 3) choices, each in 4! circles.

``check`` counts the circles of 5 from a row of 5 and multiplies by the choices listed."""
from itertools import combinations, permutations
from math import comb, factorial

PARAMS = {'a': 2, 'b': 3}
ANSWER = 3600
VARIANTS = [{'a': 3, 'b': 2}, {'a': 1}]


def solve(a=2, b=3):
    return comb(6, a) * comb(5, b) * factorial(a + b - 1)


def check(a=2, b=3):
    rounds = {p[p.index(0):] + p[:p.index(0)] for p in permutations(range(a + b))}
    picks = sum(sum(v < 6 for v in c) == a for c in combinations(range(11), a + b))
    return picks * len(rounds)
