"""ข้อ 19 — Even and divisible by 3 means a multiple of 6: C(25, 2)/C(150, 2) = 4/149.

``check`` counts pairs."""
import math
from fractions import Fraction
from itertools import combinations

PARAMS = {'N': 150, 'd': 3}
ANSWER = Fraction(4, 149)
VARIANTS = [{'N': 100}, {'d': 5}, {'N': 60, 'd': 4}]


def solve(N=150, d=3):
    return Fraction(math.comb(N // math.lcm(2, d), 2), math.comb(N, 2))


def check(N=150, d=3):
    good = [x % 2 == 0 and x % d == 0 for x in range(1, N + 1)]
    pairs = [a and b for a, b in combinations(good, 2)]
    return Fraction(sum(pairs), len(pairs))
