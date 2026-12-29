"""ข้อ 29 — Tens and units must be 9: 4 of the 16 numbers, or 0.25.

``check`` writes the numbers."""
from fractions import Fraction
from itertools import product

PARAMS = {'digits': 4, 'fixed': 2}
ANSWER = 0.25
VARIANTS = [{'digits': 5}, {'fixed': 3}, {'digits': 6, 'fixed': 1}]


def solve(digits=4, fixed=2):
    return Fraction(1, 2 ** fixed)


def check(digits=4, fixed=2):
    S = [''.join(p) for p in product('89', repeat=digits)]
    return Fraction(sum(s.endswith('9' * fixed) for s in S), len(S))
