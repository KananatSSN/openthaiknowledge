"""ข้อ 13 — a 69,000-baht ring sold at a 17% loss fetches 57,270 baht (option 3).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 69000, 'p': 17}
ANSWER = 57270
VARIANTS = [{'p': 12}, {'base': 75000}, {'base': 48000, 'p': 25}]


def solve(base=69000, p=17):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=69000, p=17):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
