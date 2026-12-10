"""ข้อ 2 — 4,800 baht less 23% is 3,696 baht (option 4).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 4800, 'p': 23}
ANSWER = 3696
VARIANTS = [{'p': 15}, {'base': 5200}, {'base': 3900, 'p': 12}]


def solve(base=4800, p=23):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=4800, p=23):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
