"""ข้อ 4 — 5 throws give 6 and one gives 12: 1/6. The answer is the pair (numerator, denominator).

``check`` lists the throws; k is the 6."""
from fractions import Fraction
from math import gcd

PARAMS = {'k': 6}
ANSWER = (1, 6)
VARIANTS = [{'k': 5}]


def solve(k=6):
    p = Fraction(sum(6 - abs(7 - s) for s in range(k, 13, k)), 36)
    return (p.numerator, p.denominator)


def check(k=6):
    n = sum((a + b) % k == 0 for a in range(1, 7) for b in range(1, 7))
    g = gcd(n, 36)
    return (n // g, 36 // g)

