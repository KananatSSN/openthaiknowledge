"""ข้อ 19 — 750 − 75 = 675.

``check`` takes 10 % off each shirt; p is the 375."""
from fractions import Fraction

PARAMS = {'p': 375}
ANSWER = 675
VARIANTS = [{'p': 250}]


def solve(p=375):
    return 2 * p * 90 // 100


def check(p=375):
    return 2 * (Fraction(p) - Fraction(p, 10))

