"""ข้อ 11 — a 28% profit on a 500-baht bag is 140 baht (option 2).

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 500, 'p': 28}
ANSWER = 140
VARIANTS = [{'p': 35}, {'base': 800}, {'base': 650, 'p': 12}]


def solve(base=500, p=28):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=500, p=28):
    new = Fraction(base * (100 + p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
