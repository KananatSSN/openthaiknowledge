"""ข้อ 21 — 90/5.5 = 180/11 minutes.

``check`` tests the elevenths of a minute; h is the 3 of three o'clock."""
from fractions import Fraction
from math import gcd

PARAMS = {'h': 3}
ANSWER = 191
VARIANTS = [{'h': 4}]


def solve(h=3):
    t = Fraction(60 * h, 11)
    return t.numerator + t.denominator


def check(h=3):
    k = next(k for k in range(660) if 6 * Fraction(k, 11) == 30 * h + Fraction(k, 22))
    g = gcd(k, 11)
    return (k + 11) // g

