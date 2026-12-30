"""ข้อ 28 — 1 − 0.6 · 0.5 = 7/10.

``check`` counts equally likely cases; w is the woman's 50%."""
from fractions import Fraction
from math import gcd

PARAMS = {'w': 50}
ANSWER = 70
VARIANTS = [{'w': 60}]


def solve(w=50):
    p = 1 - Fraction(60, 100) * Fraction(100 - w, 100)
    return p.numerator * p.denominator


def check(w=50):
    good = sum(m < 40 or f < w for m in range(100) for f in range(100))
    g = gcd(good, 10000)
    return (good // g) * (10000 // g)

