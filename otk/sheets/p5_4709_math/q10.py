"""ข้อ 10 — a 5,000-baht oven sold at a 12% loss fetches 4,400 baht (option 2).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 5000, 'p': 12}
ANSWER = 4400
VARIANTS = [{'p': 15}, {'base': 6500}, {'base': 3200, 'p': 25}]


def solve(base=5000, p=12):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=5000, p=12):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
