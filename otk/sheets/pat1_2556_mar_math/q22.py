"""ข้อ 22 — both even gives 9 pairs; 4 with an odd number gives 2·3 = 6: 15/36.

``k`` is the divisor 4. ``check`` lists the 36 rolls."""
from fractions import Fraction
from math import gcd

PARAMS = {'k': 4}
ANSWER = Fraction(15, 36)
VARIANTS = [{'k': 3}, {'k': 6}, {'k': 12}]


def solve(k):
    # when the first die shows a, the second must be a multiple of k/gcd(a, k)
    return Fraction(sum(6 // (k // gcd(a, k)) for a in range(1, 7)), 36)


def check(k):
    return Fraction(sum(a * b % k == 0 for a in range(1, 7) for b in range(1, 7)), 36)
