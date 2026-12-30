"""ข้อ 15 — 300, 330, 297.

``check`` takes 1% of the food; f is the price of the food."""
from fractions import Fraction

PARAMS = {'f': 300}
ANSWER = 297
VARIANTS = [{'f': 400}]


def solve(f=300):
    return f * Fraction(110, 100) * Fraction(90, 100)


def check(f=300):
    # +10% and −10% together take 1% away
    return f - f / 100

