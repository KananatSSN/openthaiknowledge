"""ข้อ 22 — 25,000 baht less 25% is 18,750 baht.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 25000, 'p': 25}
ANSWER = 18750
VARIANTS = [{'p': 20}, {'base': 32000}, {'base': 18400, 'p': 15}]


def solve(base=25000, p=25):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=25000, p=25):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
