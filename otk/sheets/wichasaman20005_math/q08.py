"""ข้อ 8 — a cup is 2 different flavours of 10: C(9, 2)/C(10, 2) = 36/45 = 0.8 cups avoid coconut.

n flavours, k per cup, ``bad`` flavours to avoid. ``check`` lists every cup."""
import itertools
import math
from fractions import Fraction

PARAMS = {'n': 10, 'k': 2, 'bad': 1}
ANSWER = Fraction(4, 5)
VARIANTS = [{'n': 8, 'k': 3, 'bad': 2}, {'n': 6}, {'n': 12, 'k': 4, 'bad': 3}]


def solve(n=10, k=2, bad=1):
    return Fraction(math.comb(n - bad, k), math.comb(n, k))


def check(n=10, k=2, bad=1):
    cups = list(itertools.combinations(range(n), k))
    good = [c for c in cups if all(f >= bad for f in c)]
    return Fraction(len(good), len(cups))
