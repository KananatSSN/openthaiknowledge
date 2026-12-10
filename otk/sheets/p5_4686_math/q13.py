"""ข้อ 13 — 15% off a 680-baht shirt is 15/100 × 680 = 102 baht (option 3).

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 680, 'p': 15}
ANSWER = 102
VARIANTS = [{'p': 20}, {'base': 840}, {'base': 460, 'p': 25}]


def solve(base=680, p=15):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=680, p=15):
    new = Fraction(base * (100 - p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
