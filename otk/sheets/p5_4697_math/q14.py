"""ข้อ 14 — 1,990 baht less 20% is 1,592 baht (option 2).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 1990, 'p': 20}
ANSWER = 1592
VARIANTS = [{'p': 30}, {'base': 2450}, {'base': 1200, 'p': 15}]


def solve(base=1990, p=20):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=1990, p=20):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
