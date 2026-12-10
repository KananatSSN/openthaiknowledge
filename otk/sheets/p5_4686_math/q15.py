"""ข้อ 15 — 1,500 − 20% of 1,500 = 1,200 baht (option 3). The answer is the value of that expression.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 1500, 'p': 20}
ANSWER = 1200
VARIANTS = [{'p': 30}, {'base': 1800}, {'base': 640, 'p': 15}]


def solve(base=1500, p=20):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=1500, p=20):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
