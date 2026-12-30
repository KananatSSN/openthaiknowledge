"""ข้อ 28 — The last white ball comes with the 8th ball or later: 1 − C(7,4)/C(12,4) = 92/99.

``check`` lists the places of the white balls; n is the 8."""
from fractions import Fraction
from itertools import combinations
from math import comb, gcd

PARAMS = {'n': 8}
ANSWER = 191
VARIANTS = [{'n': 9}]


def solve(n=8):
    p = 1 - Fraction(comb(n - 1, 4), comb(12, 4))
    return p.numerator + p.denominator


def check(n=8):
    places = list(combinations(range(1, 13), 4))
    good = sum(max(p) >= n for p in places)
    k = gcd(good, len(places))
    return (good + len(places)) // k

