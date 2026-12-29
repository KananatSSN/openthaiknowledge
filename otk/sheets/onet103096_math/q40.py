"""ข้อ 40 — Only two 500-baht notes stay under 1,200 baht: 1 − 1/10 = 0.9.

``check`` lists the pairs."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'thousands': 3, 'halves': 2}
ANSWER = 0.9
VARIANTS = [{'thousands': 2}, {'halves': 4}, {'thousands': 5, 'halves': 3}]


def solve(thousands=3, halves=2):
    return 1 - Fraction(comb(halves, 2), comb(thousands + halves, 2))


def check(thousands=3, halves=2):
    pairs = list(combinations([1000] * thousands + [500] * halves, 2))
    return Fraction(sum(a + b > 1200 for a, b in pairs), len(pairs))
