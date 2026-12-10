"""ข้อ 10 — a 950-baht bag sold at 20% profit fetches 1,140 baht (option 1).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 950, 'p': 20}
ANSWER = 1140
VARIANTS = [{'p': 30}, {'base': 1200}, {'base': 640, 'p': 15}]


def solve(base=950, p=20):
    v = Fraction(base * (100 + p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=950, p=20):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base + cut
    return int(v) if v.denominator == 1 else float(v)
