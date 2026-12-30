"""ข้อ 11 — 40, 20 and 50 minutes.

``check`` works in hours; b is the break."""
from fractions import Fraction

PARAMS = {'b': 20}
ANSWER = 110
VARIANTS = [{'b': 15}]


def solve(b=20):
    return 60 * 2 // 3 + b + 60 * 5 // 6


def check(b=20):
    return (Fraction(2, 3) + Fraction(b, 60) + Fraction(5, 6)) * 60

