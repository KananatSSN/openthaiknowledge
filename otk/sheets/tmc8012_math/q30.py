"""ข้อ 30 — p(k) ≥ p(k − 1) exactly when 3k ≤ 230, so the largest value is at k = 76.

``check`` compares the probabilities exactly; m is the number of marked fish caught."""
from fractions import Fraction
from math import comb

PARAMS = {'m': 3}
ANSWER = 76
VARIANTS = [{'m': 4}]


def solve(m=3):
    return 10 * 23 // m


def check(m=3):
    def p(k):
        return Fraction(comb(10, m) * comb(k - 10, 23 - m), comb(k, 23))
    return max(range(33, 400), key=p)
