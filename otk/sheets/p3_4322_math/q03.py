"""ข้อ 3 — only เมจิ at 13.25 baht is cheaper than 13.75 baht (option 2).

The answer is the 1-based option cheaper than the given price. ``check`` compares in satang."""

from fractions import Fraction

PARAMS = {'price': 13.75, 'opts': [14.0, 13.25, 15.5, 15.75]}
ANSWER = 2
VARIANTS = [{'price': 13.5}, {'opts': [12.75, 14.25, 15.5, 15.75]}, {'price': 15.6, 'opts': [16.0, 15.75, 15.5, 15.75]}]


def solve(price=13.75, opts=[14.0, 13.25, 15.5, 15.75]):
    ok = [i + 1 for i, x in enumerate(opts) if Fraction(str(x)) < Fraction(str(price))]
    return ok[0] if len(ok) == 1 else None


def check(price=13.75, opts=[14.0, 13.25, 15.5, 15.75]):
    ok = [i + 1 for i, x in enumerate(opts) if round(x * 100) < round(price * 100)]
    return ok[0] if len(ok) == 1 else None
