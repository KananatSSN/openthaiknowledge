"""ข้อ 5 — a 1,500-baht shirt at 10% off costs 1,350 baht (option 3).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 1500, 'p': 10}
ANSWER = 1350
VARIANTS = [{'p': 15}, {'base': 2400}, {'base': 860, 'p': 25}]


def solve(base=1500, p=10):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=1500, p=10):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
