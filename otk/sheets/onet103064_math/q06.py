"""ข้อ 6 — 6/2 − 3/5 = 2.4 = 2 2/5.

``check`` tries every choice; top is the largest digit."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'top': 6}
ANSWER = 2.4
TOL = 1e-09
VARIANTS = [{'top': 7}]


def solve(top=6):
    return top / 2 - 0.6


def check(top=6):
    return float(max(Fraction(a, b) - Fraction(c, d) for a, b, c, d in permutations((2, 3, 4, 5, top), 4)))

