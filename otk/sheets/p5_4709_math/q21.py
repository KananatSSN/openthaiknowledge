"""ข้อ 21 — a 30% profit on an 8,200-baht watch is 2,460 baht.

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 8200, 'p': 30}
ANSWER = 2460
VARIANTS = [{'p': 25}, {'base': 9600}, {'base': 5400, 'p': 15}]


def solve(base=8200, p=30):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=8200, p=30):
    new = Fraction(base * (100 + p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
