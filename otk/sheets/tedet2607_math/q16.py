"""ข้อ 16 — 1 − 1/7 · 1/9 = 62/63.

``check`` counts in a grid of 7 by 9; h is the 8 of 8/9."""
from fractions import Fraction
from math import gcd

PARAMS = {'h': 8}
ANSWER = 125
VARIANTS = [{'h': 7}]


def solve(h=8):
    p = 1 - Fraction(1, 7) * Fraction(9 - h, 9)
    return p.numerator + p.denominator


def check(h=8):
    hit = sum(i < 6 or j < h for i in range(7) for j in range(9))
    k = gcd(hit, 63)
    return hit // k + 63 // k

