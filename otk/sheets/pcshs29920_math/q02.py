"""ข้อ 1.2 — cost 31200/1.3 = 24000; selling at 90% of 31200 = 28080 leaves 4080 profit, 17%.

The answer is the profit percentage. ``check`` searches the cost price."""

from fractions import Fraction

PARAMS = {'tag': 31200, 'markup': 30, 'off': 10}
ANSWER = 17
VARIANTS = [{'off': 20}, {'markup': 50}, {'tag': 26000, 'off': 15}]


def solve(tag=31200, markup=30, off=10):
    cost = Fraction(tag * 100, 100 + markup)
    v = (Fraction(tag * (100 - off), 100) - cost) * 100 / cost
    return int(v) if v.denominator == 1 else float(v)


def check(tag=31200, markup=30, off=10):
    for cost in range(1, tag + 1):
        if cost * (100 + markup) == tag * 100:
            v = Fraction(tag * (100 - off) - 100 * cost, cost)
            return int(v) if v.denominator == 1 else float(v)
    return None
