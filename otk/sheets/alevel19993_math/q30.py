"""ข้อ 30 — r² = 72/8 = 9 and r = 3, so a₁ = 2 and a₄ = 54.

``check`` tries positive ratios in tenths."""
from fractions import Fraction

PARAMS = {'low': 8, 'high': 72}
ANSWER = 54
VARIANTS = [{'low': 12, 'high': 48}, {'low': 10, 'high': 160}, {'low': 6, 'high': 216}]


def solve(low=8, high=72):
    r = (high / low) ** 0.5
    return high * r / (1 + r)


def check(low=8, high=72):
    for k in range(1, 1000):
        r = Fraction(k, 10)
        a = low / (1 + r)
        if a * r ** 2 + a * r ** 3 == high:
            return a * r ** 3
