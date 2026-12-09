"""ข้อ 24 — sorted largest first: 7/2, 11/8, 7/8, 3/4, …; the fourth is 3/4, so numerator plus denominator is 7.

The answer is that sum. ``check`` compares the fractions as decimals."""

from fractions import Fraction

PARAMS = {'fracs': ((1, 3), (5, 8), (3, 4), (2, 3), (7, 2), (1, 4), (7, 8), (9, 16), (11, 8)), 'k': 4}
ANSWER = 7
VARIANTS = [{'k': 1}, {'k': 9}, {'k': 6}]


def solve(fracs=((1, 3), (5, 8), (3, 4), (2, 3), (7, 2), (1, 4), (7, 8), (9, 16), (11, 8)), k=4):
    f = sorted((Fraction(a, b) for a, b in fracs), reverse=True)[k - 1]
    return f.numerator + f.denominator


def check(fracs=((1, 3), (5, 8), (3, 4), (2, 3), (7, 2), (1, 4), (7, 8), (9, 16), (11, 8)), k=4):
    a, b = sorted(fracs, key=lambda t: -t[0] / t[1])[k - 1]
    from math import gcd
    g = gcd(a, b)
    return a // g + b // g
