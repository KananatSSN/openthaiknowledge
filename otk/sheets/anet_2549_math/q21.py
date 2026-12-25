"""ข้อ 21 — two negative (6), two positive (10) or 0 and any other (9): 25 of 45 pairs, 5/9.

The cards run from ``lo`` to ``hi``. ``check`` lists the pairs."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'lo': -4, 'hi': 5}
ANSWER = Fraction(5, 9)
VARIANTS = [{'lo': -1}, {'hi': 1}, {'lo': -6, 'hi': 6}]


def solve(lo, hi):
    return 1 - Fraction(-lo * hi, comb(hi - lo + 1, 2))


def check(lo, hi):
    pairs = list(combinations(range(lo, hi + 1), 2))
    return Fraction(sum(a * b >= 0 for a, b in pairs), len(pairs))
