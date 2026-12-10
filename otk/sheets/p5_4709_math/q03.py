"""ข้อ 3 — 540 baht less 30% is 378 baht (option 3).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 540, 'p': 30}
ANSWER = 378
VARIANTS = [{'p': 20}, {'base': 680}, {'base': 450, 'p': 15}]


def solve(base=540, p=30):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=540, p=30):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
