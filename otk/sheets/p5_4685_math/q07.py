"""ข้อ 7 — a 20% loss on a 950-baht skirt is 190 baht (option 2).

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 950, 'p': 20}
ANSWER = 190
VARIANTS = [{'p': 30}, {'base': 1200}, {'base': 640, 'p': 15}]


def solve(base=950, p=20):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=950, p=20):
    new = Fraction(base * (100 - p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
