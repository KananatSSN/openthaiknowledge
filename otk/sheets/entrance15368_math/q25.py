"""ข้อ 25 — (1, 5), (2, 3), (2, 4) and (2, 5): 4 of 20.

``check`` lists the draws in the other order, largest product first."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'low': 4, 'high': 12}
ANSWER = 0.2
VARIANTS = [{'high': 16}, {'low': 7}]


def solve(low=4, high=12):
    return F(sum(low < x * y < high for y in range(2, 6) for x in range(1, y)), 20)


def check(low=4, high=12):
    draws = list(permutations(range(1, 6), 2))
    good = {frozenset(d) for d in draws if low < d[0] * d[1] < high}
    return F(len(good), len(draws))
