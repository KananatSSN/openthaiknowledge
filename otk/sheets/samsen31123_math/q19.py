"""ข้อ 19 — selling at 340 with 25% profit on cost: cost 272, profit 68 a bag, so 81600 is 1200 bags.

The answer is the bags. ``check`` tries the cost price."""

from fractions import Fraction

PARAMS = {'price': 340, 'pct': 25, 'profit': 81600}
ANSWER = 1200
VARIANTS = [{'profit': 40800}, {'pct': 70, 'profit': 140000}, {'price': 400, 'profit': 80000}]


def solve(price=340, pct=25, profit=81600):
    cost = Fraction(price * 100, 100 + pct)
    v = profit / (price - cost)
    return int(v) if v.denominator == 1 else float(v)


def check(price=340, pct=25, profit=81600):
    cost = next(c for c in range(1, price) if c * (100 + pct) == price * 100)
    return profit // (price - cost) if profit % (price - cost) == 0 else profit / (price - cost)
