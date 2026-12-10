"""ข้อ 6 — a 24,990-baht TV sold at a 20% loss fetches 19,992 baht (option 2).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 24990, 'p': 20}
ANSWER = 19992
VARIANTS = [{'p': 10}, {'base': 18500}, {'base': 12400, 'p': 25}]


def solve(base=24990, p=20):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=24990, p=20):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
