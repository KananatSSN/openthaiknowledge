"""ข้อ 9 — 15% off 1,200 baht is 180 baht (option 1).

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 1200, 'p': 15}
ANSWER = 180
VARIANTS = [{'p': 20}, {'base': 1600}, {'base': 840, 'p': 25}]


def solve(base=1200, p=15):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=1200, p=15):
    new = Fraction(base * (100 - p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
