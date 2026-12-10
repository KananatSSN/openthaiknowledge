"""ข้อ 1.9 — 18,399 − 9,600 = 8,799 over 7 months: 1,257 baht a month.

The answer is the monthly payment. ``check`` tries payments."""

from fractions import Fraction

PARAMS = {'price': 18399, 'down': 9600, 'months': 7}
ANSWER = 1257
VARIANTS = [{'down': 11399}, {'months': 3, 'down': 3399}, {'price': 20000, 'down': 6000}]


def solve(price=18399, down=9600, months=7):
    v = Fraction(price - down, months)
    return int(v) if v.denominator == 1 else float(v)


def check(price=18399, down=9600, months=7):
    return next((p for p in range(1, price) if p * months + down == price), None)
