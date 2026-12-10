"""ข้อ 8 — a 10% loss on a 22,000-baht oven is 2,200 baht (option 3).

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 22000, 'p': 10}
ANSWER = 2200
VARIANTS = [{'p': 15}, {'base': 18000}, {'base': 9600, 'p': 25}]


def solve(base=22000, p=10):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=22000, p=10):
    new = Fraction(base * (100 - p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
