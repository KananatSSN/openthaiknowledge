"""ข้อ 8 — 25,500 baht less 10% is 22,950 baht (option 1).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 25500, 'p': 10}
ANSWER = 22950
VARIANTS = [{'p': 15}, {'base': 28000}, {'base': 18400, 'p': 25}]


def solve(base=25500, p=10):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=25500, p=10):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
