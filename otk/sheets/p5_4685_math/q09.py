"""ข้อ 9 — a 7,500-baht ring sold at a 25% loss fetches 5,625 baht (option 4).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 7500, 'p': 25}
ANSWER = 5625
VARIANTS = [{'p': 20}, {'base': 8400}, {'base': 6000, 'p': 15}]


def solve(base=7500, p=25):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=7500, p=25):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
