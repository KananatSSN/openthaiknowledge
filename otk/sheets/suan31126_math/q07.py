"""ข้อ 7 — the cost is 2400/1.2 = 2000; 85% of 2400 is 2040: a profit of 40 baht.

The answer is the profit. ``check`` tries the cost."""

from fractions import Fraction

PARAMS = {'tag': 2400, 'markup': 20, 'off': 15}
ANSWER = 40
VARIANTS = [{'off': 10}, {'tag': 3000}, {'markup': 25}]


def solve(tag=2400, markup=20, off=15):
    cost = Fraction(tag * 100, 100 + markup)
    v = tag * Fraction(100 - off, 100) - cost
    return int(v) if v.denominator == 1 else float(v)


def check(tag=2400, markup=20, off=15):
    cost = next(c for c in range(1, tag) if c * (100 + markup) == tag * 100)
    v = tag - tag * off / 100 - cost
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
