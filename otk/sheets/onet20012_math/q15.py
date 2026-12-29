"""ข้อ 15 — The pairs 1 and 11 up to 10 and 20 are 10 of the 190 pairs: 1/19.

``check`` lists the pairs."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 20, 'gap': 10}
ANSWER = Fraction(1, 19)
VARIANTS = [{'gap': 4}, {'n': 15}, {'n': 12, 'gap': 5}]


def solve(n=20, gap=10):
    return Fraction(n - gap, comb(n, 2))


def check(n=20, gap=10):
    pairs = list(combinations(range(1, n + 1), 2))
    return Fraction(sum(b - a == gap for a, b in pairs), len(pairs))
