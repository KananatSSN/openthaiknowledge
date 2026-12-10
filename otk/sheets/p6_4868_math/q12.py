"""ข้อ 12 — 90% of 1250 plus 70% of 1250 = 1125 + 875 = 2000 baht (option 1).

The answer is the total paid. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` subtracts the discounts."""

from fractions import Fraction

PARAMS = {'price': 1250, 'd1': 10, 'd2': 30}
ANSWER = 2000
VARIANTS = [{'d2': 20}, {'price': 800}, {'price': 1500, 'd1': 5, 'd2': 15}]
TOL = 1e-9


def solve(price=1250, d1=10, d2=30):
    v = Fraction(price * (100 - d1) + price * (100 - d2), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(price=1250, d1=10, d2=30):
    return 2 * price - price * d1 / 100 - price * d2 / 100
