"""ข้อ 10 — 12% off 23,700 baht is (12/100) × 23,700 = 2,844 baht (option 3). The answer is the value of that expression.

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 23700, 'p': 12}
ANSWER = 2844
VARIANTS = [{'p': 15}, {'base': 25600}, {'base': 18400, 'p': 25}]


def solve(base=23700, p=12):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=23700, p=12):
    new = Fraction(base * (100 - p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
