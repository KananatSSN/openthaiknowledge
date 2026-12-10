"""ข้อ 22 — a 5,990-baht bed at 20% off sells for 4,792 baht.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 5990, 'p': 20}
ANSWER = 4792
VARIANTS = [{'p': 15}, {'base': 7200}, {'base': 4500, 'p': 30}]


def solve(base=5990, p=20):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=5990, p=20):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
