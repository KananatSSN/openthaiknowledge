"""ข้อ 4 — a 15,000-baht salary raised by 15% is 17,250 baht (option 4).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 15000, 'p': 15}
ANSWER = 17250
VARIANTS = [{'p': 8}, {'base': 18000}, {'base': 12500, 'p': 12}]


def solve(base=15000, p=15):
    v = Fraction(base * (100 + p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=15000, p=15):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base + cut
    return int(v) if v.denominator == 1 else float(v)
