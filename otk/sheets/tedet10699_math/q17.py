"""ข้อ 17 — 72% of 60% of 250.

``check`` takes the other uses away; s is the 250 km²."""
from fractions import Fraction

PARAMS = {'s': 250}
ANSWER = 108
VARIANTS = [{'s': 500}]


def solve(s=250):
    return s * Fraction(100 - 24 - 10 - 6, 100) * Fraction(100 - 12 - 9 - 7, 100)


def check(s=250):
    homes = s - sum(Fraction(s * p, 100) for p in (24, 10, 6))
    return homes - sum(homes * p / 100 for p in (12, 9, 7))

