"""ข้อ 16 — 80% of the tag must be 110% of 2000 = 2200, so the tag is 2750.

The answer is the tag price. ``check`` tries tags."""

from fractions import Fraction

PARAMS = {'cost': 2000, 'off': 20, 'profit': 10}
ANSWER = 2750
VARIANTS = [{'off': 12}, {'profit': 20}, {'cost': 3000}]


def solve(cost=2000, off=20, profit=10):
    v = Fraction(cost * (100 + profit), 100 - off)
    return int(v) if v.denominator == 1 else float(v)


def check(cost=2000, off=20, profit=10):
    for tag in range(cost, 10 * cost):
        if tag * (100 - off) == cost * (100 + profit):
            return tag
    return None
