"""ข้อ 17 — 6a = 15b gives a : b = 5 : 2, and HCF 2 makes a = 10, b = 4, so a + b = 14.

pa/(qb) = 3 with HCF g. ``check`` searches."""
import math
from fractions import Fraction

PARAMS = {'p': 6, 'q': 5, 'g': 2}
ANSWER = 14
VARIANTS = [{'g': 3}, {'p': 4}, {'p': 9, 'q': 2, 'g': 5}]


def solve(p=6, q=5, g=2):
    ratio = Fraction(3 * q, p)
    return g * (ratio.numerator + ratio.denominator)


def check(p=6, q=5, g=2):
    return next(a + b for b in range(1, 300) for a in range(1, 300) if p * a == 3 * q * b and math.gcd(a, b) == g)
