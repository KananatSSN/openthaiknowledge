"""ข้อ 6 — a 6,800-baht washer sold at 6% profit fetches 7,208 baht (option 1).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 6800, 'p': 6}
ANSWER = 7208
VARIANTS = [{'p': 8}, {'base': 7500}, {'base': 5400, 'p': 15}]


def solve(base=6800, p=6):
    v = Fraction(base * (100 + p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=6800, p=6):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base + cut
    return int(v) if v.denominator == 1 else float(v)
