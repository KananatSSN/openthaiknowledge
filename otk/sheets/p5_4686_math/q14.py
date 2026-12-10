"""ข้อ 14 — a 20% profit on a 1,780-baht bike is 20/100 × 1,780 = 356 baht (option 4). The answer is the value of that expression.

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 1780, 'p': 20}
ANSWER = 356
VARIANTS = [{'p': 15}, {'base': 2400}, {'base': 960, 'p': 25}]


def solve(base=1780, p=20):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=1780, p=20):
    new = Fraction(base * (100 + p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
