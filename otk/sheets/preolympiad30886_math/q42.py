"""ข้อ 42 — 2,000 baht is the remaining 25%, so the price is 8,000 baht.

``check`` raises the price until the remainder matches."""
from fractions import Fraction

PARAMS = {'percent': 75, 'left': 2000}
ANSWER = 8000
VARIANTS = [{'percent': 60}, {'left': 1500}, {'percent': 20, 'left': 4800}]


def solve(percent=75, left=2000):
    return Fraction(100 * left, 100 - percent)


def check(percent=75, left=2000):
    return next(p for p in range(100, 100_000, 100) if p - p * percent / 100 == left)
