"""ข้อ 11 — 560 baht less 30% is 392 baht (option 2).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 560, 'p': 30}
ANSWER = 392
VARIANTS = [{'p': 25}, {'base': 640}, {'base': 480, 'p': 15}]


def solve(base=560, p=30):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=560, p=30):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
