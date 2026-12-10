"""ข้อ 21 — 15% off a 300-baht pair of trousers is 45 baht.

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 300, 'p': 15}
ANSWER = 45
VARIANTS = [{'p': 20}, {'base': 460}, {'base': 640, 'p': 25}]


def solve(base=300, p=15):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=300, p=15):
    new = Fraction(base * (100 - p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
