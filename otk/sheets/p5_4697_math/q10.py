"""ข้อ 10 — 8% off 69,000 baht is a 5,520-baht discount (option 3).

The answer is the amount of the change. ``check`` works out the new price and subtracts."""

from fractions import Fraction

PARAMS = {'base': 69000, 'p': 8}
ANSWER = 5520
VARIANTS = [{'p': 5}, {'base': 75000}, {'base': 48000, 'p': 12}]


def solve(base=69000, p=8):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=69000, p=8):
    new = Fraction(base * (100 - p), 100)
    v = abs(new - base)
    return int(v) if v.denominator == 1 else float(v)
