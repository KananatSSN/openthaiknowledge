"""ข้อ 12 — 88,000 + 25% of 88,000 = 110,000 baht (option 2). The answer is the value of that expression.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 88000, 'p': 25}
ANSWER = 110000
VARIANTS = [{'p': 15}, {'base': 96000}, {'base': 64000, 'p': 35}]


def solve(base=88000, p=25):
    v = Fraction(base * (100 + p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=88000, p=25):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base + cut
    return int(v) if v.denominator == 1 else float(v)
