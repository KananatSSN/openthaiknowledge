"""ข้อ 13 — 7% VAT on 18900 is 1323, so she pays 18900 + 1323 = 20223 baht (option 2).

The answer is the amount paid. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` multiplies by 1.07."""

from fractions import Fraction

PARAMS = {'price': 18900, 'vat': 7}
ANSWER = 20223
VARIANTS = [{'price': 10000}, {'vat': 10}, {'price': 4500, 'vat': 7}]
TOL = 1e-9


def solve(price=18900, vat=7):
    v = Fraction(price * vat, 100) + price
    return int(v) if v.denominator == 1 else float(v)


def check(price=18900, vat=7):
    return price * (100 + vat) / 100
