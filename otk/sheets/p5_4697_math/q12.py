"""ข้อ 12 — spending 25% of 1,800 baht leaves 1,350 baht (option 2).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 1800, 'p': 25}
ANSWER = 1350
VARIANTS = [{'p': 40}, {'base': 2400}, {'base': 1500, 'p': 12}]


def solve(base=1800, p=25):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=1800, p=25):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
