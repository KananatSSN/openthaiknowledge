"""ข้อ 22 — an 8,500-baht watch sold at a 5% loss fetches 8,075 baht.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 8500, 'p': 5}
ANSWER = 8075
VARIANTS = [{'p': 10}, {'base': 9200}, {'base': 6400, 'p': 15}]


def solve(base=8500, p=5):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=8500, p=5):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
