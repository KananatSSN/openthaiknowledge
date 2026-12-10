"""ข้อ 8 — 3,000,000 baht less a 7% commission leaves 2,790,000 baht (option 3).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 3000000, 'p': 7}
ANSWER = 2790000
VARIANTS = [{'p': 5}, {'base': 2500000}, {'base': 1800000, 'p': 3}]


def solve(base=3000000, p=7):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=3000000, p=7):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
