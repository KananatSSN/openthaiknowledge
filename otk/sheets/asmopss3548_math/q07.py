"""ข้อ 7 — 1 + 4, 2 + 3, 2 + 8, 3 + 7, 4 + 6 and 7 + 8: 6/28 = 3/14.

``solve`` counts remainders; ``check`` lists the pairs."""
from fractions import Fraction
from math import gcd

PARAMS = {'k': 5}
ANSWER = 11
VARIANTS = [{'k': 3}]


def solve(k=5):
    left = [sum(b % k == r for b in range(1, 9)) for r in range(k)]
    twice = sum(left[r] * left[-r % k] for r in range(k)) - sum(2 * b % k == 0 for b in range(1, 9))
    p = Fraction(twice, 56)
    return p.denominator - p.numerator


def check(k=5):
    pairs = [(a, b) for a in range(1, 9) for b in range(a + 1, 9)]
    good = sum((a + b) % k == 0 for a, b in pairs)
    return (len(pairs) - good) // gcd(good, len(pairs))
