"""ข้อ 10 — 9,600 + 8% of 9,600 = 10,368 baht (option 4). The answer is the value of that expression.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 9600, 'p': 8}
ANSWER = 10368
VARIANTS = [{'p': 12}, {'base': 8500}, {'base': 4400, 'p': 25}]


def solve(base=9600, p=8):
    v = Fraction(base * (100 + p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=9600, p=8):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base + cut
    return int(v) if v.denominator == 1 else float(v)
