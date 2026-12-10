"""ข้อ 9 — 4,800 + 5% of 4,800 = 5,040 baht (option 1). The answer is the value of that expression.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 4800, 'p': 5}
ANSWER = 5040
VARIANTS = [{'p': 8}, {'base': 5200}, {'base': 3600, 'p': 15}]


def solve(base=4800, p=5):
    v = Fraction(base * (100 + p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=4800, p=5):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base + cut
    return int(v) if v.denominator == 1 else float(v)
