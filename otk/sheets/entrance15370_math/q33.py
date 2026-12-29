"""ข้อ 33 — green and white on top: 2! · 2!/4! = 1/6.

``check`` lists the 24 pieces."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'n': 4}                               # colours; two of them are red and yellow
ANSWER = F(1, 6)
VARIANTS = [{'n': 5}, {'n': 6}]


def solve(n=4):
    return F((n - 2) * (n - 3), n * (n - 1))


def check(n=4):
    pieces = list(permutations(range(n)))
    return F(sum(min(p[:2]) > 1 for p in pieces), len(pieces))
