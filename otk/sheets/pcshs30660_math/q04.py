"""ข้อ 1.4 — cost 40500/1.35 = 30000; 90% of 40500 is 36450, a profit of 21.5%.

The answer is the profit percentage. ``check`` searches the cost price."""

from fractions import Fraction

PARAMS = {'tag': 40500, 'markup': 35, 'off': 10}
ANSWER = 21.5
VARIANTS = [{'off': 20}, {'markup': 50}, {'tag': 27000, 'off': 5}]


def solve(tag=40500, markup=35, off=10):
    cost = Fraction(tag * 100, 100 + markup)
    v = (Fraction(tag * (100 - off), 100) - cost) * 100 / cost
    return int(v) if v.denominator == 1 else float(v)


def check(tag=40500, markup=35, off=10):
    for cost in range(1, tag + 1):
        if cost * (100 + markup) == tag * 100:
            v = Fraction(tag * (100 - off) - 100 * cost, cost)
            return int(v) if v.denominator == 1 else float(v)
    return None
