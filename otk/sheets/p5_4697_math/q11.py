"""ข้อ 11 — 6,480 baht less 25% is 4,860 baht (option 3).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 6480, 'p': 25}
ANSWER = 4860
VARIANTS = [{'p': 20}, {'base': 7200}, {'base': 5600, 'p': 15}]


def solve(base=6480, p=25):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=6480, p=25):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
