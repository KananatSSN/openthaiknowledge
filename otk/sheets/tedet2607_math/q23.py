"""ข้อ 23 — The slope lies between 1/4 and 1: 19 of 36 pairs.

``check`` tests whether A and B lie on different sides of the line; h is the height of B."""
from fractions import Fraction
from math import gcd

PARAMS = {'h': 1}
ANSWER = 55
VARIANTS = [{'h': 2}]


def solve(h=1):
    p = Fraction(sum(4 * b >= h * a and b <= a for a in range(1, 7) for b in range(1, 7)), 36)
    return p.numerator + p.denominator


def check(h=1):
    n = sum((2 * a - 2 * b) * (h * a - 4 * b) <= 0 for a in range(1, 7) for b in range(1, 7))
    k = gcd(n, 36)
    return n // k + 36 // k

