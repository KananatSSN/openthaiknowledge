"""ข้อ 18 — of the 10 triples from 0, 2, 4, 6, 8, six add to more than 10: 6 of C(10, 3) = 120, 1/20.

10 is ``s``. ``solve`` counts the sums of three halves; ``check`` lists the draws."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'s': 10}
ANSWER = Fraction(1, 20)
VARIANTS = [{'s': 5}, {'s': 16}, {'s': 12}]


def solve(s):
    ways = {(0, 0): 1}                                    # (how many taken, their sum) -> ways
    for v in range(5):
        for (k, t), w in list(ways.items()):
            ways[k + 1, t + v] = ways.get((k + 1, t + v), 0) + w
    return Fraction(sum(w for (k, t), w in ways.items() if k == 3 and 2 * t > s), comb(10, 3))


def check(s):
    draws = list(combinations(range(10), 3))
    return Fraction(sum(all(v % 2 == 0 for v in d) and sum(d) > s for d in draws), len(draws))
